from __future__ import annotations
import json,time,uuid
from pathlib import Path
import yaml
from .context import ChatTokenCounter,build_context
from .data import load_inputs
from .llm import make_client,call_one
from .metrics import answer_summary,retrieval_summary
from .utils import read_jsonl,write_json,append_jsonl,utc_now,git_metadata,package_versions,sha256_file,verify_selection_commit,mlflow_metric_name


def _context(ranking,claim,variant,documents,counter,budget):
    tx,msgs,tokens=build_context(claim['claim'],ranking['lists'][variant][:3],documents,counter,budget)
    from .data import contains_rationale
    return {'transmitted':tx,'messages':msgs,'prompt_tokens':tokens,'rationale_transmitted':contains_rationale(tx,claim)}


def run_holdout(config,endpoint,resume=None):
    git_metadata(require_clean=True)
    if not endpoint.get('model_revision') or str(endpoint.get('model_revision')).lower().startswith('fill '):
        raise RuntimeError('Holdout requires the exact pinned LLM model_revision in endpoint.yaml.')
    if not endpoint.get('weights_format'):
        raise RuntimeError('Holdout requires weights_format in endpoint.yaml.')
    sel_path=Path('selection.json')
    if not sel_path.exists(): raise RuntimeError('No frozen selection.json. Run select_variant.py first.')
    selection=json.loads(sel_path.read_text(encoding='utf-8'))
    verify_selection_commit(selection)
    if selection.get('config_sha256')!=sha256_file('configs/lr3.yaml'):
        raise RuntimeError('Frozen selection/config mismatch; holdout is blocked.')
    if selection.get('endpoint_sha256')!=sha256_file('endpoint.yaml') or selection.get('schema_sha256')!=sha256_file('response_schema.json'):
        raise RuntimeError('Endpoint or JSON Schema changed after dev selection; holdout blocked.')
    if selection.get('selection_rule_sha256')!=sha256_file('selection_rule.json'):
        raise RuntimeError('Selection rule changed after dev selection; holdout blocked.')
    frozen_artifacts={
        'data/manifest.json':selection.get('dev_data_manifest_sha256'),
        'data/lr2_import_manifest.json':selection.get('lr2_import_manifest_sha256'),
        'index/dev_rankings.jsonl':selection.get('dev_rankings_sha256'),
        'index/dev_retrieval_metrics.csv':selection.get('dev_metrics_sha256'),
        'index/dev_retrieval_manifest.json':selection.get('dev_retrieval_manifest_sha256'),
        'index/passport.json':selection.get('dense_passport_sha256'),
        'index/manifest.json':selection.get('dense_index_manifest_sha256'),
    }
    for path,digest in frozen_artifacts.items():
        if not digest or not Path(path).exists() or sha256_file(path)!=digest:
            raise RuntimeError(f'Holdout blocked: frozen artifact changed or missing: {path}')
    started_path=Path('holdout_started.json')
    if not started_path.exists(): raise RuntimeError('Holdout retrieval stage has not been opened; run build_holdout_rankings.py first.')
    started=json.loads(started_path.read_text(encoding='utf-8'))
    if started.get('selection_sha256')!=sha256_file(sel_path): raise RuntimeError('Holdout selection lock mismatch.')
    if started.get('config_sha256')!=sha256_file('configs/lr3.yaml'):
        raise RuntimeError('Holdout retrieval was opened under a different config.')
    for name,digest in selection.get('prompt_hashes',{}).items():
        if sha256_file(Path('prompts')/name)!=digest: raise RuntimeError(f'Prompt {name} changed after dev selection.')
    rankings_path=Path('index/holdout_rankings.jsonl')
    if not rankings_path.exists(): raise FileNotFoundError('Run build_holdout_rankings.py after selection first')
    rankings={str(r['claim_id']):r for r in read_jsonl(rankings_path)}
    holdout_manifest=Path('index/holdout_retrieval_manifest.json')
    if not holdout_manifest.exists(): raise FileNotFoundError('Holdout retrieval passport is missing.')
    passport=json.loads(holdout_manifest.read_text(encoding='utf-8'))
    if passport.get('rankings_sha256')!=sha256_file(rankings_path):
        raise RuntimeError('Holdout rankings do not match their retrieval passport.')
    _,documents,_,holdout,_=load_inputs()
    if len(rankings)!=210 or set(rankings)!={str(c['id']) for c in holdout}:
        raise ValueError('Holdout retrieval must include exactly all 210 holdout claims')
    selected=selection['selected_variant']
    if selected not in ('bm25','rrf','rrf_ce'): raise ValueError(f'Invalid selected variant {selected}')

    marker_path=Path('holdout_generation_run.json')
    if marker_path.exists(): marker=json.loads(marker_path.read_text(encoding='utf-8'))
    else: marker=None
    root=Path(config['runs'].get('root','runs')); root.mkdir(exist_ok=True)
    if resume:
        if marker is None or marker.get('run_id')!=resume: raise RuntimeError('Resume run_id does not match the first holdout run marker')
        run_id=resume; run_dir=root/run_id
        if not run_dir.exists(): raise FileNotFoundError(f'Missing run directory {run_dir}')
        metadata=json.loads((run_dir/'metadata.json').read_text(encoding='utf-8'))
        if metadata.get('selection_sha256')!=sha256_file(sel_path): raise RuntimeError('Selection changed since holdout run started')
        if metadata.get('holdout_rankings_sha256')!=sha256_file(rankings_path): raise RuntimeError('Holdout retrieval rankings changed since generation started')
    else:
        if marker is not None: raise RuntimeError(f'Holdout generation already started ({marker.get("run_id")}). Use --resume {marker.get("run_id")}; do not create a second holdout run.')
        run_id=f'holdout_generation_{time.strftime("%Y%m%d_%H%M%S")}_{uuid.uuid4().hex[:6]}'
        run_dir=root/run_id; run_dir.mkdir()
        metadata={'run_id':run_id,'work':'LR3','experiment':'holdout_generation','status':'running',
                  'started_at':utc_now(),'commit':git_metadata(False)['commit'],'versions':package_versions(),
                  'model':endpoint.get('model'),'model_revision':endpoint.get('model_revision'),
                  'weights_format':endpoint.get('weights_format'),'server':endpoint.get('server'),
                  'hardware':endpoint.get('hardware'),'endpoint':endpoint['base_url'],
                  'tokenizer':config['llm']['tokenizer'],'temperature':config['llm']['temperature'],
                  'max_output_tokens':config['llm']['max_output_tokens'],
                  'selected_variant':selected,'selection_sha256':sha256_file(sel_path),
                  'config_sha256':sha256_file('configs/lr3.yaml'),
                  'holdout_rankings_sha256':sha256_file(rankings_path),'n_claims':210,
                  'expected_llm_calls':420,'input_token_budget':config['llm']['input_token_budget']}
        write_json(metadata,run_dir/'metadata.json')
        (run_dir/'config.yaml').write_text(yaml.safe_dump(config,sort_keys=False,allow_unicode=True),encoding='utf-8')
        marker={'run_id':run_id,'started_at':utc_now(),'selection_sha256':sha256_file(sel_path),
                'status':'running','policy':'one initial holdout run; use --resume after interruption'}
        write_json(marker,marker_path)

    counter=ChatTokenCounter(config['llm']['tokenizer'])
    budget=int(config['llm']['input_token_budget'])
    if not counter.exact: budget=int(budget*(1-float(config['llm'].get('reserve_fraction_if_usage_only',.1))))
    client=make_client(endpoint,config['llm'].get('timeout_seconds',300))
    schema=json.loads(Path('response_schema.json').read_text(encoding='utf-8'))
    results_path=run_dir/'results.jsonl'
    existing=read_jsonl(results_path) if results_path.exists() else []
    latest={(str(r.get('claim_id')),r.get('variant')):r for r in existing}
    try:
        for variant in ('dense',selected):
            for i,claim in enumerate(holdout,1):
                cid=str(claim['id']); prev=latest.get((cid,variant))
                if prev and prev.get('status') in ('completed','invalid_response','prompt_token_budget_violation'):
                    continue
                ctx=_context(rankings[cid],claim,variant,documents,counter,budget)
                rec=call_one(client,endpoint.get('model',config['llm']['model']),schema,claim,variant,
                    rankings[cid],ctx,int(config['llm']['input_token_budget']),
                    int(config['llm']['max_output_tokens']),float(config['llm']['temperature']))
                append_jsonl(results_path,rec); latest[(cid,variant)]=rec
            print(f'holdout {variant}: {sum(1 for (cid,v) in latest if v==variant)}/210 unique queries',flush=True)
        expected={(str(c['id']),v) for c in holdout for v in ('dense',selected)}
        present=set(latest)
        missing=expected-present
        unresolved=[key for key,row in latest.items() if key in expected and row.get('status')=='api_error']
        if missing or unresolved:
            raise RuntimeError(f'Holdout generation not complete: missing={len(missing)}, API errors={len(unresolved)}. Results are saved; resume the same run ID {run_id}.')
        final_rows=list(latest.values())
        summary={}
        for variant in ('dense',selected):
            summary[variant]=answer_summary([r for r in final_rows if r.get('variant')==variant])
        transitions={}
        dense_map={str(r['claim_id']):r for r in final_rows if r.get('variant')=='dense'}
        alt_map={str(r['claim_id']):r for r in final_rows if r.get('variant')==selected}
        ids=sorted(set(dense_map)&set(alt_map))
        transitions={'paired_n':len(ids),
            'fixed':sum(not dense_map[x].get('correct_label') and alt_map[x].get('correct_label') for x in ids),
            'broken':sum(dense_map[x].get('correct_label') and not alt_map[x].get('correct_label') for x in ids),
            'both_correct':sum(dense_map[x].get('correct_label') and alt_map[x].get('correct_label') for x in ids),
            'both_wrong':sum(not dense_map[x].get('correct_label') and not alt_map[x].get('correct_label') for x in ids)}
        _,_,_,holdout_claims,_=load_inputs()
        retrieval={v:retrieval_summary(read_jsonl(rankings_path),holdout_claims,v) for v in ('dense','bm25','rrf','rrf_ce')}
        results={'generation':summary,'paired_dense_to_selected':transitions,'retrieval':retrieval,
                 'holdout_class_distribution':{lab:sum(c.get('gold_label')==lab for c in holdout) for lab in ('SUPPORT','CONTRADICT','NOINFO')}}
        write_json(results,run_dir/'metrics.json')
        metadata.update({'status':'completed','ended_at':utc_now(),'results_count':len(final_rows),
                         'selected_variant':selected,'selection_sha256':sha256_file(sel_path)})
        write_json(metadata,run_dir/'metadata.json')
        marker.update({'status':'completed','ended_at':utc_now(),'metrics_sha256':sha256_file(run_dir/'metrics.json')})
        write_json(marker,marker_path)
        print(json.dumps({'run_id':run_id,'selected_variant':selected,'results':results},ensure_ascii=False,indent=2))
        try:
            import mlflow
            mlflow.set_tracking_uri(config['runs'].get('mlflow_tracking_uri','sqlite:///mlflow.db'))
            mlflow.set_experiment(config['runs'].get('mlflow_experiment','lr3_rag_retrieval'))
            with mlflow.start_run(run_name=run_id):
                mlflow.set_tags({'work':'LR3','experiment':'holdout_generation','selected_variant':selected})
                for variant,row in summary.items():
                    mlflow.log_metric(mlflow_metric_name(f'{variant}.accuracy'),row['accuracy'])
                    mlflow.log_metric(mlflow_metric_name(f'{variant}.correct_citation_fraction_positive'),row['correct_citation_fraction_positive'])
                mlflow.log_artifacts(str(run_dir),artifact_path='run')
        except Exception as e: write_json({'mlflow_error':repr(e)},run_dir/'mlflow_warning.json')
    except Exception as exc:
        metadata.update({'status':'failed','ended_at':utc_now(),'last_error':repr(exc)})
        write_json(metadata,run_dir/'metadata.json')
        (run_dir/'error.txt').write_text(repr(exc)+'\n',encoding='utf-8')
        marker.update({'status':'failed','last_failure_at':utc_now(),'last_error':repr(exc)})
        write_json(marker,marker_path)
        raise
    finally: client.close()
    return run_dir
