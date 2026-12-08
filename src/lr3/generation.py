from __future__ import annotations
import json, time, uuid
from pathlib import Path
import yaml
from .context import ChatTokenCounter,build_context
from .data import load_inputs
from .llm import make_client,call_one
from .metrics import answer_summary,validate_response,correct_citation
from .utils import read_jsonl,write_json,append_jsonl,utc_now,git_metadata,package_versions,sha256_file,mlflow_metric_name


def _context(ranking,claim,variant,documents,counter,budget):
    transmitted,messages,tokens=build_context(claim['claim'],ranking['lists'][variant][:3],documents,counter,budget)
    return {'transmitted':transmitted,'messages':messages,'prompt_tokens':tokens,
            'rationale_transmitted':__import__('src.lr3.data',fromlist=['contains_rationale']).contains_rationale(transmitted,claim)}


def _existing_dense_baseline(claims,rankings,documents,counter,budget,config,endpoint):
    root=Path('data/lr2_source_runs')
    if not root.exists(): return None,'No imported LR2 run artifacts.'
    expected_model=endpoint.get('model',config['llm']['model'])
    expected_endpoint=endpoint['base_url']
    claim_map={str(c['id']):c for c in claims}
    import_manifest_path=Path('data/lr2_import_manifest.json')
    if not import_manifest_path.exists(): return None,'LR2 import manifest missing; cannot prove source commit/config compatibility.'
    import_manifest=json.loads(import_manifest_path.read_text(encoding='utf-8'))
    source_commit=import_manifest.get('source_git_commit')
    if not source_commit or import_manifest.get('source_git_dirty'):
        return None,'LR2 source project was not a clean committed tree at import; Dense baseline reuse cannot be proven.'
    if not endpoint.get('model_revision') or str(endpoint.get('model_revision')).lower().startswith('fill '):
        return None,'Exact LLM model revision is not pinned in endpoint.yaml; rerun Dense rather than assume compatibility.'
    if not endpoint.get('weights_format'):
        return None,'LLM weights format is not recorded; rerun Dense rather than assume compatibility.'
    for run_dir in sorted(root.iterdir(),reverse=True):
        meta_path=run_dir/'metadata.json'; results_path=run_dir/'results.jsonl'
        if not (meta_path.exists() and results_path.exists()): continue
        meta=json.loads(meta_path.read_text(encoding='utf-8'))
        if meta.get('experiment')!='exp1' or meta.get('status')!='completed': continue
        if meta.get('commit')!=source_commit: continue
        if meta.get('model')!=expected_model or meta.get('endpoint')!=expected_endpoint: continue
        if meta.get('model_revision')!=endpoint.get('model_revision'): continue
        if meta.get('weights_format')!=endpoint.get('weights_format'): continue
        if meta.get('tokenizer')!=config['llm']['tokenizer']: continue
        if float(meta.get('temperature',-1))!=float(config['llm']['temperature']): continue
        if int(meta.get('input_token_budget',-1))!=int(config['llm']['input_token_budget']): continue
        if int(meta.get('max_output_tokens',-1))!=int(config['llm']['max_output_tokens']): continue
        rows=read_jsonl(results_path)
        byid={str(r.get('claim_id')):r for r in rows if r.get('mode')=='rag' and r.get('k')==3}
        if set(byid)!=set(claim_map): continue
        if any(r.get('status')=='api_error' for r in byid.values()): continue
        # Strong compatibility check: recreate every exact LR2 prompt and ensure it is byte-identical.
        valid=True
        for cid,c in claim_map.items():
            expected_context=_context(rankings[cid],c,'dense',documents,counter,budget)
            row=byid[cid]
            if row.get('prompt')!=expected_context['messages']:
                valid=False; break
            if row.get('transmitted')!=expected_context['transmitted']:
                valid=False; break
        if valid:
            return [byid[cid] for cid in claim_map],f'Reused compatible LR2 run {run_dir.name}'
    return None,'No fully compatible LR2 RAG k=3 baseline found; Dense will be rerun on dev.'


def _make_run_dir(split):
    root=Path('runs'); root.mkdir(exist_ok=True)
    run_id=f'{split}_generation_{time.strftime("%Y%m%d_%H%M%S")}_{uuid.uuid4().hex[:6]}'
    d=root/run_id; d.mkdir()
    return run_id,d


def run_dev_generation(config,endpoint,force_dense=False,resume=None):
    git_metadata(require_clean=True)
    if not endpoint.get('model_revision') or str(endpoint.get('model_revision')).lower().startswith('fill '):
        raise RuntimeError('Pin endpoint.model_revision to the exact LLM Hugging Face commit before official generation; run python pin_llm_revision.py.')
    if not endpoint.get('weights_format'):
        raise RuntimeError('Record the local LLM weights_format in endpoint.yaml (for example FP16).')
    _,documents,dev,_,_=load_inputs()
    rankings={r['claim_id']:r for r in read_jsonl('index/dev_rankings.jsonl')}
    if len(rankings)!=90: raise ValueError('Need 90 dev rankings first')
    counter=ChatTokenCounter(config['llm']['tokenizer'])
    budget=int(config['llm']['input_token_budget'])
    if not counter.exact: budget=int(budget*(1-float(config['llm'].get('reserve_fraction_if_usage_only',.1))))
    if resume:
        d=Path('runs')/resume
        if not d.exists(): raise FileNotFoundError(f'Cannot resume {d}')
        meta=json.loads((d/'metadata.json').read_text(encoding='utf-8'))
        if meta.get('experiment')!='dev_generation' or meta.get('config_sha256')!=sha256_file('configs/lr3.yaml'):
            raise RuntimeError('Resume configuration/experiment mismatch')
        run_id=resume
    else:
        run_id,d=_make_run_dir('dev')
    meta={'run_id':run_id,'work':'LR3','experiment':'dev_generation','status':'running','started_at':utc_now(),
          'commit':git_metadata(False)['commit'],'versions':package_versions(),'model':endpoint.get('model'),
          'model_revision':endpoint.get('model_revision'),'weights_format':endpoint.get('weights_format'),
          'server':endpoint.get('server'),'hardware':endpoint.get('hardware'),
          'endpoint':endpoint['base_url'],'tokenizer':config['llm']['tokenizer'],'temperature':config['llm']['temperature'],
          'input_token_budget':config['llm']['input_token_budget'],'effective_budget':budget,
          'prompt_hashes':{x:sha256_file(Path('prompts')/x) for x in ('system.txt','rag_user.txt')},
          'schema_sha256':sha256_file('response_schema.json'),'config_sha256':sha256_file('configs/lr3.yaml'),
          'endpoint_sha256':sha256_file('endpoint.yaml'),
          'retrieval_sha256':sha256_file('index/dev_rankings.jsonl'),'cross_encoder_revision':json.loads(Path('index/dev_retrieval_manifest.json').read_text())['cross_encoder']['revision']}
    if resume:
        meta=json.loads((d/'metadata.json').read_text(encoding='utf-8'))
        if meta.get('endpoint')!=endpoint['base_url'] or meta.get('model')!=endpoint.get('model'):
            raise RuntimeError('Resume endpoint/model mismatch')
        if meta.get('model_revision')!=endpoint.get('model_revision') or meta.get('weights_format')!=endpoint.get('weights_format'):
            raise RuntimeError('Resume LLM revision/weights format mismatch')
        if meta.get('endpoint_sha256')!=sha256_file('endpoint.yaml'):
            raise RuntimeError('Resume blocked: endpoint.yaml changed.')
        if meta.get('retrieval_sha256')!=sha256_file('index/dev_rankings.jsonl'):
            raise RuntimeError('Resume blocked: dev rankings changed.')
        if meta.get('schema_sha256')!=sha256_file('response_schema.json'):
            raise RuntimeError('Resume blocked: JSON Schema changed.')
        for name,digest in meta.get('prompt_hashes',{}).items():
            if sha256_file(Path('prompts')/name)!=digest:
                raise RuntimeError(f'Resume blocked: prompt changed: {name}')
    else:
        write_json(meta,d/'metadata.json')
        (d/'config.yaml').write_text(Path('configs/lr3.yaml').read_text(encoding='utf-8'),encoding='utf-8')
    results_path=d/'results.jsonl'; results_path.touch(exist_ok=True)
    client=make_client(endpoint,config['llm'].get('timeout_seconds',300))
    schema=json.loads(Path('response_schema.json').read_text(encoding='utf-8'))
    prior=read_jsonl(results_path)
    done={(str(r.get('claim_id')),r.get('variant')) for r in prior if r.get('status') in ('completed','invalid_response','prompt_token_budget_violation')}
    dense_rows,dense_note=_existing_dense_baseline(dev,rankings,documents,counter,budget,config,endpoint) if not force_dense and not resume else (None,meta.get('dense_baseline_note','Dense rerun required for this resumed series.'))
    if resume: dense_note=meta.get('dense_baseline_note',dense_note)
    meta['dense_baseline_note']=dense_note; write_json(meta,d/'metadata.json')
    try:
        # Reuse an LR2 baseline only when the exact source commit and every reconstructed prompt/context match.
        if dense_rows is not None:
            for old in dense_rows:
                cid=str(old['claim_id'])
                if (cid,'dense') in done: continue
                claim=next(c for c in dev if str(c['id'])==cid)
                rec=dict(old); rec['variant']='dense'; rec['source']='LR2-compatible-baseline'; rec['claim_id']=cid
                rec['retrieval_top20']=rankings[cid]['lists']['dense']
                ctx=_context(rankings[cid],claim,'dense',documents,counter,budget)
                rec['transmitted']=ctx['transmitted']; rec['rationale_transmitted']=ctx['rationale_transmitted']
                # Re-evaluate the stored raw output using LR3's explicit separation of label accuracy
                # and citation correctness (a wrong citation does not erase a correct label).
                parsed=validate_response(rec.get('raw_response') or '', 'dense',ctx['transmitted'])
                obj=parsed.get('parsed_json')
                label_ok=bool(parsed.get('label_parse_valid') and isinstance(obj,dict) and obj.get('label')==claim.get('gold_label'))
                rec.update({'parsed_json':obj,'parse_status':parsed.get('parse_status'),
                            'label_parse_valid':bool(parsed.get('label_parse_valid')),
                            'validation_errors':parsed.get('validation_errors',[]),
                            'citation_valid':parsed.get('citation_valid'),
                            'predicted_label':obj.get('label') if isinstance(obj,dict) else None,
                            'correct_label':label_ok,
                            'correct_citation':bool(parsed.get('parse_status')=='valid' and correct_citation(obj,claim)),
                            'status':'completed' if parsed.get('label_parse_valid') else 'invalid_response'})
                append_jsonl(results_path,rec); done.add((cid,'dense'))
        variants=['rrf','rrf_ce']
        if dense_rows is None: variants=['dense']+variants
        for variant in variants:
            for i,claim in enumerate(dev,1):
                cid=str(claim['id'])
                if (cid,variant) in done: continue
                rank=rankings[cid]; ctx=_context(rank,claim,variant,documents,counter,budget)
                rec=call_one(client,endpoint.get('model',config['llm']['model']),schema,claim,variant,rank,ctx,
                             int(config['llm']['input_token_budget']),int(config['llm']['max_output_tokens']),float(config['llm']['temperature']))
                append_jsonl(results_path,rec)
                if rec.get('status')!='api_error': done.add((cid,variant))
                if i%10==0: print(f'{variant}: processed {i}/90',flush=True)
        all_rows=read_jsonl(results_path)
        latest={}
        for rec in all_rows: latest[(str(rec.get('claim_id')),rec.get('variant'))]=rec
        all_rows=list(latest.values())
        metrics={}
        for variant in ('dense','rrf','rrf_ce'):
            subset=[r for r in all_rows if r.get('variant')==variant]
            metrics[variant]=answer_summary(subset)
        transitions={}
        for a,b in (('dense','rrf'),('dense','rrf_ce'),('rrf','rrf_ce')):
            aa={r['claim_id']:r for r in all_rows if r.get('variant')==a}
            bb={r['claim_id']:r for r in all_rows if r.get('variant')==b}
            ids=sorted(set(aa)&set(bb))
            transitions[f'{a}_to_{b}']={'paired_n':len(ids),
                'fixed':sum(not aa[x].get('correct_label') and bb[x].get('correct_label') for x in ids),
                'broken':sum(aa[x].get('correct_label') and not bb[x].get('correct_label') for x in ids),
                'both_correct':sum(aa[x].get('correct_label') and bb[x].get('correct_label') for x in ids),
                'both_wrong':sum(not aa[x].get('correct_label') and not bb[x].get('correct_label') for x in ids)}
        write_json({'metrics':metrics,'paired_transitions':transitions,'dense_baseline_note':dense_note},d/'metrics.json')
        expected={(str(c['id']),v) for c in dev for v in ('dense','rrf','rrf_ce')}
        if not expected.issubset({(str(x.get('claim_id')),x.get('variant')) for x in all_rows}):
            raise RuntimeError('Dev generation incomplete; resume the same run ID to finish missing query/variant pairs.')
        unresolved=[(str(x.get('claim_id')),x.get('variant')) for x in all_rows if x.get('status')=='api_error']
        if unresolved:
            raise RuntimeError(f'{len(unresolved)} API errors remain; results are saved. Resume the same run ID to retry them: {run_id}')
        meta.update({'status':'completed','ended_at':utc_now(),'records':len(all_rows)})
        write_json(meta,d/'metadata.json')
        write_json({'run_id':run_id,'results_path':str(results_path),'metrics_path':str(d/'metrics.json'),'dense_baseline_note':dense_note},'dev_generation_run.json')
        # MLflow is optional at execution time but records each series if available.
        try:
            import mlflow
            mlflow.set_tracking_uri(config['runs'].get('mlflow_tracking_uri','sqlite:///mlflow.db'))
            mlflow.set_experiment(config['runs'].get('mlflow_experiment','lr3_rag_retrieval'))
            with mlflow.start_run(run_name=run_id):
                mlflow.set_tags({'work':'LR3','experiment':'dev_generation','model':endpoint.get('model')})
                for name,row in metrics.items():
                    for key in ('accuracy','correct_citation_fraction_positive','rationale_transmitted_fraction_positive'):
                        if row.get(key) is not None: mlflow.log_metric(mlflow_metric_name(f'{name}.{key}'),row[key])
                mlflow.log_artifacts(str(d),artifact_path='run')
        except Exception as e: write_json({'mlflow_error':repr(e)},d/'mlflow_warning.json')
        print(json.dumps({'run_id':run_id,'metrics':metrics,'paired_transitions':transitions,'dense_baseline_note':dense_note},ensure_ascii=False,indent=2))
    except Exception as exc:
        meta.update({'status':'failed','ended_at':utc_now(),'last_error':repr(exc)})
        write_json(meta,d/'metadata.json')
        (d/'error.txt').write_text(repr(exc)+'\n',encoding='utf-8')
        raise
    finally: client.close()
    return d
