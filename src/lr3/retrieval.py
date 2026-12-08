from __future__ import annotations
import json, time
from pathlib import Path
import numpy as np
import yaml
from .bm25 import BM25Index,document_text,tokenize
from .rrf import reciprocal_rank_fusion
from .dense import DenseRetriever
from .reranker import CrossEncoderReranker
from .context import ChatTokenCounter,build_context
from .data import load_inputs,contains_rationale
from .metrics import retrieval_summary
from .utils import read_jsonl,write_json,append_jsonl,sha256_file,sha256_obj,doc_sort_key,utc_now,git_metadata,package_versions,verify_selection_commit,mlflow_metric_name


def _legacy_rankings():
    p=Path('index/rankings.jsonl')
    if not p.exists(): raise FileNotFoundError('LR2 index/rankings.jsonl is required to verify Dense top-5')
    return {str(x['claim_id']):x for x in read_jsonl(p)}


def _reorder_score(rows):
    rows=sorted(rows,key=lambda x:(-float(x['score']),doc_sort_key(x['doc_id'])))
    for i,x in enumerate(rows,1): x['rank']=i
    return rows


def run_retrieval(split_name,config,resume=False):
    if split_name not in ('dev','holdout'): raise ValueError('split_name must be dev or holdout')
    from .utils import git_metadata
    git_metadata(require_clean=True)
    corpus,documents,dev,holdout,split=load_inputs()
    claims=dev if split_name=='dev' else holdout
    out_path=Path('index')/f'{split_name}_rankings.jsonl'
    manifest_path=Path('index')/f'{split_name}_retrieval_manifest.json'
    run_pointer=Path('index')/f'{split_name}_retrieval_run.json'
    if out_path.exists() and not resume:
        raise FileExistsError(f'{out_path} already exists. Use --resume to continue the same retrieval run.')
    if split_name=='holdout':
        sel_path=Path('selection.json')
        if not sel_path.exists(): raise RuntimeError('Dev selection.json must exist before any holdout retrieval.')
        selection=json.loads(sel_path.read_text(encoding='utf-8'))
        verify_selection_commit(selection)
        if selection.get('config_sha256')!=sha256_file('configs/lr3.yaml'):
            raise RuntimeError('Holdout blocked: config hash differs from frozen selection.json')
        if selection.get('endpoint_sha256')!=sha256_file('endpoint.yaml'):
            raise RuntimeError('Holdout blocked: endpoint/model configuration changed after selection.')
        if selection.get('schema_sha256')!=sha256_file('response_schema.json'):
            raise RuntimeError('Holdout blocked: JSON Schema changed after selection.')
        if selection.get('selection_rule_sha256')!=sha256_file('selection_rule.json'):
            raise RuntimeError('Holdout blocked: selection rule changed after selection.')
        frozen_artifacts = {
            'index/dev_retrieval_metrics.csv': selection.get('dev_metrics_sha256'),
            'index/dev_rankings.jsonl': selection.get('dev_rankings_sha256'),
            'data/manifest.json': selection.get('dev_data_manifest_sha256'),
            'data/lr2_import_manifest.json': selection.get('lr2_import_manifest_sha256'),
            'index/passport.json': selection.get('dense_passport_sha256'),
            'index/manifest.json': selection.get('dense_index_manifest_sha256'),
            'index/dev_retrieval_manifest.json': selection.get('dev_retrieval_manifest_sha256'),
        }
        for path,digest in frozen_artifacts.items():
            if not digest or not Path(path).exists() or sha256_file(path)!=digest:
                raise RuntimeError(f'Holdout blocked: frozen dev artifact changed or is missing: {path}')
        for name,digest in selection.get('prompt_hashes',{}).items():
            if sha256_file(Path('prompts')/name)!=digest:
                raise RuntimeError(f'Holdout blocked: prompt {name} changed after selection.')
        started_path=Path('holdout_started.json')
        if not started_path.exists():
            write_json({'started_at':utc_now(),'selection_sha256':sha256_file(sel_path),
                        'config_sha256':sha256_file('configs/lr3.yaml'),'status':'running'},started_path)
        else:
            marker=json.loads(started_path.read_text(encoding='utf-8'))
            if not resume: raise RuntimeError('Holdout retrieval was already opened. Use --resume only to continue its incomplete rankings.')
            if marker.get('selection_sha256')!=sha256_file(sel_path): raise RuntimeError('Selection file changed after holdout started.')

    if run_pointer.exists():
        if not resume: raise FileExistsError(f'{run_pointer} already exists; continue with --resume.')
        pointer=json.loads(run_pointer.read_text(encoding='utf-8'))
        run_id=pointer['run_id']; run_dir=Path('runs')/run_id
        if not run_dir.exists(): raise FileNotFoundError(f'Missing retrieval run directory {run_dir}')
        run_meta=json.loads((run_dir/'metadata.json').read_text(encoding='utf-8'))
        if run_meta.get('config_sha256')!=sha256_file('configs/lr3.yaml'):
            raise RuntimeError('Cannot resume retrieval with a changed config.')
        if run_meta.get('split')!=split_name: raise RuntimeError('Retrieval run split mismatch.')
        for path,key in (('data/manifest.json','data_manifest_sha256'),
                         ('data/lr2_import_manifest.json','lr2_import_manifest_sha256'),
                         ('index/vectors.npy','dense_vectors_sha256'),
                         ('index/manifest.json','dense_index_manifest_sha256')):
            expected=run_meta.get(key)
            if expected and sha256_file(path)!=expected:
                raise RuntimeError(f'Cannot resume retrieval: frozen input changed: {path}')
    else:
        if resume: raise FileNotFoundError('No previous retrieval run pointer exists; cannot resume.')
        run_id=f'{split_name}_retrieval_{time.strftime("%Y%m%d_%H%M%S")}_{__import__("uuid").uuid4().hex[:6]}'
        run_dir=Path('runs')/run_id; run_dir.mkdir(parents=True,exist_ok=False)
        run_meta={'run_id':run_id,'work':'LR3','experiment':f'{split_name}_retrieval','split':split_name,
                  'status':'running','started_at':utc_now(),'commit':git_metadata(False)['commit'],
                  'versions':package_versions(),'config_sha256':sha256_file('configs/lr3.yaml'),
                  'data_manifest_sha256':sha256_file('data/manifest.json'),
                  'lr2_import_manifest_sha256':sha256_file('data/lr2_import_manifest.json'),
                  'dense_vectors_sha256':sha256_file('index/vectors.npy'),
                  'dense_index_manifest_sha256':sha256_file('index/manifest.json'),
                  'cross_encoder_model':config['retrieval']['reranker_model'],
                  'endpoint':None,'note':'Retrieval-only run; model generation is logged separately.'}
        write_json(run_meta,run_dir/'metadata.json')
        (run_dir/'config.yaml').write_text(yaml.safe_dump(config,sort_keys=False,allow_unicode=True),encoding='utf-8')
        write_json({'run_id':run_id,'split':split_name,'started_at':utc_now()},run_pointer)
    results_run_path=run_dir/'results.jsonl'
    results_run_path.touch(exist_ok=True)
    cfg=config['retrieval']; corpus_docs=list(documents.values())
    if len(corpus_docs)!=5183: raise ValueError('Expected 5183 documents for BM25')
    bm25_build_started=time.perf_counter()
    bm25=BM25Index(corpus_docs,cfg.get('bm25_k1',1.2),cfg.get('bm25_b',0.75))
    bm25_build_seconds=time.perf_counter()-bm25_build_started
    dense=DenseRetriever(config)
    ce=CrossEncoderReranker(config)
    counter=ChatTokenCounter(config['llm']['tokenizer'])
    budget=int(config['llm']['input_token_budget'])
    if not counter.exact: budget=int(budget*(1.0-float(config['llm'].get('reserve_fraction_if_usage_only',0.1))))

    # Warm up both encoders outside the per-query measurements (first CPU/GPU call can include setup latency).
    if claims:
        dense.search(str(claims[0]['claim']),top_k=20)
        bm25.search(str(claims[0]['claim']),top_k=20)
        reciprocal_rank_fusion([],[],depth=20,constant=int(cfg.get('rrf_constant',60)),top_k=20)
        # One synthetic single-pair forward initializes CUDA kernels without adding a SciFact candidate pair.
        first_doc=next(iter(documents.values()))
        ce.rerank('Warmup query for reranker initialization.',
                  [{'doc_id':str(first_doc['doc_id']),'score':0.0}],documents)
    old=_legacy_rankings() if split_name=='dev' else None
    if split_name=='dev':
        missing={str(c['id']) for c in claims}-set(old)
        if missing: raise ValueError(f'Legacy LR2 rankings missing claim IDs: {sorted(missing)[:5]}')

    existing={}
    if out_path.exists():
        for row in read_jsonl(out_path): existing[str(row['claim_id'])]=row
        expected_ids={str(c['id']) for c in claims}
        if not set(existing).issubset(expected_ids): raise ValueError('Existing partial ranking file contains unexpected claim IDs')
    out_path.parent.mkdir(parents=True,exist_ok=True)
    out_path.touch(exist_ok=True)
    run_started=utc_now(); rows=list(existing.values()); timing_rows=[]; dense_checks=[]
    # Reconcile a run-local append-only journal after a process interruption.
    run_existing={str(x['claim_id']) for x in read_jsonl(results_run_path)}
    for cid,row in existing.items():
        if cid not in run_existing: append_jsonl(results_run_path,row)
    # No label/evidence is passed to any retriever or reranker. It is consulted only after ranking for diagnostics.
    for index,claim in enumerate(claims,1):
        cid=str(claim['id']); text=str(claim['claim'])
        if cid in existing:
            if split_name=='dev':
                prev=[str(x['doc_id']) for x in old[cid].get('found',[])[:5]]
                new=[str(x['doc_id']) for x in existing[cid]['lists']['dense'][:5]]
                dense_checks.append({'claim_id':cid,'legacy_top5':prev,'new_top5':new,'match':prev==new})
                if prev!=new: raise RuntimeError(f'Dense top-5 mismatch on resumed claim {cid}')
            timing_rows.append({'claim_id':cid,**existing[cid]['timings']})
            continue
        dense_rows,dense_t=dense.search(text,20)
        if split_name=='dev':
            prev=[str(x['doc_id']) for x in old[cid].get('found',[])[:5]]
            new=[str(x['doc_id']) for x in dense_rows[:5]]
            dense_checks.append({'claim_id':cid,'legacy_top5':prev,'new_top5':new,'match':prev==new})
            if prev!=new:
                raise RuntimeError(f'Dense top-5 differs from LR2 for claim {cid}: old={prev}, new={new}. Check same encoder revision, instruction, normalized vectors and corpus row order.')
        bm25_rows,bm25_s=bm25.search(text,20)
        t0=time.perf_counter()
        rrf_rows=reciprocal_rank_fusion(dense_rows,bm25_rows,depth=int(cfg.get('rrf_depth',20)),
                                        constant=float(cfg.get('rrf_constant',60)),top_k=20)
        rrf_s=time.perf_counter()-t0
        ce_rows,ce_s=ce.rerank(text,rrf_rows,documents)
        if set(x['doc_id'] for x in ce_rows)!=set(x['doc_id'] for x in rrf_rows):
            raise AssertionError('Cross-encoder changed the candidate set; it may only reorder RRF candidates')
        if len(ce_rows)!=len(rrf_rows): raise AssertionError('RRF and CE candidate counts differ')
        lists={'dense':dense_rows,'bm25':bm25_rows,'rrf':rrf_rows,'rrf_ce':ce_rows}
        contexts={}
        for variant in ('dense','bm25','rrf','rrf_ce'):
            transmitted,messages,tokens=build_context(text,lists[variant][:3],documents,counter,budget)
            contexts[variant]={'transmitted':transmitted,'prompt_tokens':tokens,
                               'rationale_transmitted':contains_rationale(transmitted,claim),
                               'transmitted_doc_ids':[x['doc_id'] for x in transmitted]}
        timings={'query_encode_s':float(dense_t['query_encode_s']),
                 'dense_search_s':float(dense_t['dense_search_s']),
                 'dense_total_s':float(dense_t['dense_total_s']),
                 'bm25_s':float(bm25_s),'rrf_s':float(rrf_s),'rerank_s':float(ce_s)}
        new_row={'claim_id':cid,'claim':text,'gold_label':claim.get('gold_label'),
                 'lists':lists,'contexts':contexts,'timings':timings,
                 'rerank_candidate_set_unchanged':True}
        rows.append(new_row); existing[cid]=new_row
        from .utils import append_jsonl
        append_jsonl(out_path,new_row)
        append_jsonl(results_run_path,new_row)
        timing_rows.append({'claim_id':cid,**timings})
        if index%10==0: print(f'{split_name}: ranked {index}/{len(claims)} claims',flush=True)
    if len(existing)!=len(claims): raise RuntimeError(f'Only {len(existing)}/{len(claims)} ranking records saved')
    if split_name=='dev':
        write_json({'dense_top5_matches_lr2':all(x['match'] for x in dense_checks),
                    'n_checked':len(dense_checks),'per_claim':dense_checks},'index/dense_top5_check.json')
    passport={'split':split_name,'created_at':utc_now(),'n_claims':len(claims),
              'n_qplus':sum(c.get('gold_label') in ('SUPPORT','CONTRADICT') for c in claims),
              'corpus_documents':len(corpus_docs),'bm25':{'token_pattern':r'[a-z0-9]+','lowercase':True,
              'stemming':False,'stopwords':False,'unique_query_terms':True,'k1':bm25.k1,'b':bm25.b,
              'idf':'ln(1 + (N - df + 0.5)/(df + 0.5))','score_dtype':'float64','positive_scores_only':True,
              'average_doc_length':bm25.avgdl},
              'rrf':{'candidate_depth':cfg.get('rrf_depth',20),'constant':cfg.get('rrf_constant',60),'top_k':20},
              'cross_encoder':{'model':ce.name,'revision':ce.revision,'resolved_revision':ce.resolved_revision,'device':ce.device,
                 'batch_size':ce.batch_size,'max_length':ce.max_length,'truncation':'only_second'},
              'dense_top20':20,'input_token_budget':budget,'token_counter_mode':counter.mode,
              'timing_rows':len(timing_rows),'bm25_index_build_seconds':bm25_build_seconds,
              'cross_encoder_scored_pairs':sum(len(r['lists']['rrf']) for r in rows),
              'cross_encoder_warmup_pairs':1,
              'rankings_sha256':sha256_file(out_path),
              'dense_vectors_sha256':sha256_file('index/vectors.npy'),
              'data_manifest_sha256':sha256_file('data/manifest.json')}
    write_json(passport,manifest_path)
    timing_path=Path('index')/f'{split_name}_search_timings.json'
    write_json({'rows':timing_rows},timing_path)
    summaries={v:retrieval_summary(rows,claims,v) for v in ('dense','bm25','rrf','rrf_ce')}
    run_metrics={'retrieval':summaries,'search_timing':{key:{
        'median_s':float(np.median([r[key] for r in timing_rows])) if timing_rows else None,
        'min_s':float(np.min([r[key] for r in timing_rows])) if timing_rows else None,
        'max_s':float(np.max([r[key] for r in timing_rows])) if timing_rows else None,
        'n_queries':len(timing_rows)} for key in ('query_encode_s','dense_search_s','dense_total_s','bm25_s','rrf_s','rerank_s')},
        'bm25_index_build_seconds':bm25_build_seconds,'cross_encoder_scored_pairs':passport['cross_encoder_scored_pairs'],
        'cross_encoder_warmup_pairs':1}
    write_json(run_metrics,run_dir/'metrics.json')
    run_meta.update({'status':'completed','ended_at':utc_now(),'records':len(rows),
                     'results_sha256':sha256_file(results_run_path),'rankings_sha256':passport['rankings_sha256'],
                     'manifest_sha256':sha256_file(manifest_path)})
    write_json(run_meta,run_dir/'metadata.json')
    try:
        import mlflow
        mlflow.set_tracking_uri(config['runs'].get('mlflow_tracking_uri','sqlite:///mlflow.db'))
        mlflow.set_experiment(config['runs'].get('mlflow_experiment','lr3_rag_retrieval'))
        with mlflow.start_run(run_name=run_id):
            mlflow.set_tags({'work':'LR3','experiment':f'{split_name}_retrieval','split':split_name,
                             'cross_encoder':ce.name,'cross_encoder_revision':str(ce.revision)})
            for variant,vals in summaries.items():
                for key,value in vals.items():
                    if isinstance(value,(int,float)) and value is not None: mlflow.log_metric(mlflow_metric_name(f'{variant}.{key}'),value)
            mlflow.log_metrics({mlflow_metric_name('bm25_index_build_seconds'):bm25_build_seconds,
                                mlflow_metric_name('cross_encoder_scored_pairs'):passport['cross_encoder_scored_pairs']})
            for key,vals in run_metrics['search_timing'].items():
                mlflow.log_metric(mlflow_metric_name(f'{key}.median_s'),vals['median_s'])
            mlflow.log_artifacts(str(run_dir),artifact_path='run')
    except Exception as exc:
        write_json({'mlflow_error':repr(exc)},run_dir/'mlflow_warning.json')
    print(json.dumps({'run_id':run_id,'passport':passport,'metrics':run_metrics},ensure_ascii=False,indent=2))
    return rows
