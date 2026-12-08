from __future__ import annotations
import argparse, json, shutil, subprocess
from pathlib import Path
import yaml
from src.lr3.utils import sha256_file, write_json, read_jsonl

FILES = [
    'data/corpus.jsonl','data/claims_dev.jsonl','data/claims_dev_labeled.jsonl',
    'data/splits.json','data/manifest.json',
    'index/vectors.npy','index/doc_map.jsonl','index/documents.jsonl','index/rankings.jsonl',
    'index/passport.json','index/manifest.json',
    'configs/lr2.yaml','endpoint.yaml','response_schema.json',
    'prompts/system.txt','prompts/rag_user.txt','prompts/llm_only_user.txt'
]


def main():
    p=argparse.ArgumentParser(description='Import immutable source artifacts from the local LR2 project')
    p.add_argument('--lr2-root',required=True)
    p.add_argument('--force',action='store_true')
    p.add_argument('--skip-runs',action='store_true')
    a=p.parse_args()
    src=Path(a.lr2_root).resolve(); dst=Path('.').resolve()
    if not src.is_dir(): raise SystemExit(f'LR2 root not found: {src}')
    missing=[f for f in FILES if not (src/f).is_file()]
    if missing:
        raise SystemExit('Missing LR2 artifacts (not silently reconstructed):\n'+'\n'.join(' - '+x for x in missing))
    copied=[]
    for rel in FILES:
        target=dst/rel
        if target.exists() and not a.force:
            if sha256_file(target)!=sha256_file(src/rel):
                raise SystemExit(f'{rel} already exists and differs. Use --force only after backing it up.')
            continue
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src/rel,target); copied.append(rel)
    # Mirror LR2 exact API/prompt/schema artifacts under the LR3 project.
    shutil.copy2(src/'prompts/system.txt',dst/'prompts/system.txt')
    shutil.copy2(src/'prompts/rag_user.txt',dst/'prompts/rag_user.txt')
    shutil.copy2(src/'response_schema.json',dst/'response_schema.json')
    ep=yaml.safe_load((src/'endpoint.yaml').read_text(encoding='utf-8'))
    # Do not copy an API secret into the new project/archive.
    if ep.get('api_key') and str(ep.get('api_key')).lower() not in ('none','null',''):
        ep.pop('api_key',None); ep['api_key_env']='OPENAI_API_KEY'
    (dst/'endpoint.yaml').write_text(yaml.safe_dump(ep,sort_keys=False,allow_unicode=True),encoding='utf-8')
    l2=yaml.safe_load((src/'configs/lr2.yaml').read_text(encoding='utf-8'))
    cfg=yaml.safe_load((dst/'configs/lr3.yaml').read_text(encoding='utf-8'))
    for key in ('model','tokenizer','temperature','max_output_tokens','input_token_budget','reserve_fraction_if_usage_only','timeout_seconds'):
        if key in l2.get('llm',{}): cfg['llm'][key]=l2['llm'][key]
    for key in ('model','revision','device','batch_size','normalize_embeddings','max_seq_length','query_instruction'):
        if key in l2.get('retrieval',{}): cfg['retrieval'][key]=l2['retrieval'][key]
    (dst/'configs/lr3.yaml').write_text(yaml.safe_dump(cfg,sort_keys=False,allow_unicode=True),encoding='utf-8')
    if not a.skip_runs and (src/'runs').is_dir():
        run_dst=dst/'data/lr2_source_runs'; run_dst.mkdir(parents=True,exist_ok=True)
        for run in (src/'runs').iterdir():
            if not run.is_dir(): continue
            if (run/'metadata.json').exists() and (run/'results.jsonl').exists():
                target=run_dst/run.name
                if target.exists() and not a.force: continue
                if target.exists(): shutil.rmtree(target)
                target.mkdir(parents=True)
                for name in ('metadata.json','results.jsonl','config.yaml'):
                    if (run/name).exists(): shutil.copy2(run/name,target/name)
                copied.append(f'data/lr2_source_runs/{run.name}')
    split=json.loads((dst/'data/splits.json').read_text(encoding='utf-8'))
    claims=read_jsonl(dst/'data/claims_dev_labeled.jsonl')
    corpus=read_jsonl(dst/'data/corpus.jsonl')
    vectors=__import__('numpy').load(dst/'index/vectors.npy',mmap_mode='r')
    docs=read_jsonl(dst/'index/documents.jsonl')
    rankings=read_jsonl(dst/'index/rankings.jsonl')
    doc_map=read_jsonl(dst/'index/doc_map.jsonl')
    if len(corpus)!=5183 or len(vectors)!=5183 or len(docs)!=5183:
        raise SystemExit(f'LR2 artifacts have wrong corpus/vector sizes: {len(corpus)}, {len(vectors)}, {len(docs)}')
    if len(split.get('dev_ids',[]))!=90 or len(split.get('holdout_ids',[]))!=210:
        raise SystemExit('LR2 split must have 90 dev IDs and 210 holdout IDs; do not make a new split')
    if len(rankings)!=90: raise SystemExit(f'LR2 rankings must contain exactly the 90 dev claims, got {len(rankings)}')
    if vectors.shape[0]!=len(docs) or len(doc_map)!=len(docs): raise SystemExit('Embedding/document mapping mismatch')
    corpus_ids=[str(x['doc_id']) for x in corpus]
    document_ids=[str(x['doc_id']) for x in docs]
    mapped_ids=[str(x['doc_id']) for x in sorted(doc_map,key=lambda x:int(x['row']))]
    if corpus_ids!=document_ids or corpus_ids!=mapped_ids:
        raise SystemExit('SciFact corpus, dense vector row map and documents have different ordering')
    labeled={str(x['id']):x for x in claims}
    dev_ids={str(x) for x in split['dev_ids']}; hold_ids={str(x) for x in split['holdout_ids']}
    if set(dev_ids)|set(hold_ids)!=set(labeled) or set(dev_ids)&set(hold_ids):
        raise SystemExit('LR2 split does not partition the 300 claims_dev records')
    if {str(x['claim_id']) for x in rankings}!=dev_ids:
        raise SystemExit('LR2 saved dense rankings contain non-dev IDs or omit dev IDs')
    qdev=sum(labeled[x].get('gold_label') in ('SUPPORT','CONTRADICT') for x in dev_ids)
    qhold=sum(labeled[x].get('gold_label') in ('SUPPORT','CONTRADICT') for x in hold_ids)
    if (qdev,qhold)!=(60,128): raise SystemExit(f'Unexpected Q+ sizes {(qdev,qhold)}; expected (60,128)')
    source_manifest=json.loads((dst/'data/manifest.json').read_text(encoding='utf-8'))
    passport=json.loads((dst/'index/passport.json').read_text(encoding='utf-8'))
    if sha256_file(dst/'index/vectors.npy')!=passport.get('vectors_sha256'):
        raise SystemExit('Dense vectors SHA-256 does not match LR2 index passport')
    index_manifest=json.loads((dst/'index/manifest.json').read_text(encoding='utf-8'))
    for fname,key in [('documents.jsonl','documents_sha256'),('doc_map.jsonl','doc_map_sha256'),('rankings.jsonl','rankings_sha256')]:
        if index_manifest.get(key) and sha256_file(dst/'index'/fname)!=index_manifest[key]:
            raise SystemExit(f'LR2 index hash mismatch: {fname}')
    for fname,info in source_manifest.get('output_files',{}).items():
        pth=dst/'data'/fname
        if pth.exists() and info.get('sha256') and sha256_file(pth)!=info['sha256']:
            raise SystemExit(f'LR2 data manifest hash mismatch: {fname}')
    try:
        source_commit=subprocess.run(['git','-C',str(src),'rev-parse','HEAD'],capture_output=True,text=True,check=True).stdout.strip()
        status=subprocess.run(['git','-C',str(src),'status','--porcelain','--untracked-files=all'],capture_output=True,text=True,check=True).stdout.splitlines()
        dirty_paths=[]
        for line in status:
            if not line.strip(): continue
            path=line[3:].strip().split(' -> ')[-1].strip('"')
            dirty_paths.append(path)
        # Allow generated/ignored coursework artifacts to remain uncommitted, but never
        # allow modified code, configs, prompts, schemas or experiment scripts when
        # considering reuse of previous Dense answers.
        generated_prefixes=('data/','index/','runs/','mlartifacts/','mlruns/')
        generated_names={'mlflow.db','optuna.db'}
        code_dirty_paths=[x for x in dirty_paths if not x.startswith(generated_prefixes) and x not in generated_names]
        source_worktree_dirty=bool(dirty_paths)
        source_dirty=bool(code_dirty_paths)
    except (FileNotFoundError,subprocess.CalledProcessError):
        source_commit=None; source_dirty=None; source_worktree_dirty=None; dirty_paths=[]; code_dirty_paths=[]
    # Pin the dense query encoder to the resolved LR2 revision where available.
    if passport.get('resolved_revision'):
        cfg['retrieval']['revision']=passport['resolved_revision']
        (dst/'configs/lr3.yaml').write_text(yaml.safe_dump(cfg,sort_keys=False,allow_unicode=True),encoding='utf-8')
    summary={'lr2_source':str(src),'source_git_commit':source_commit,'source_git_dirty':source_dirty,
             'source_worktree_dirty':source_worktree_dirty,'source_dirty_files':dirty_paths,
             'source_code_dirty_files':code_dirty_paths,
             'copied':copied,'corpus_records':len(corpus),'embedding_shape':list(vectors.shape),
             'dev_records':len(dev_ids),'holdout_records':len(hold_ids),'qplus_dev':qdev,'qplus_holdout':qhold,
             'archive_sha256':source_manifest.get('archive_sha256'),'dense_vectors_sha256':sha256_file(dst/'index/vectors.npy'),
             'dense_encoder':passport.get('encoder_model'),'dense_revision':passport.get('resolved_revision') or passport.get('requested_revision'),
             'lr2_config_sha256':sha256_file(dst/'configs/lr2.yaml'),'endpoint_sha256':sha256_file(dst/'endpoint.yaml'),
             'response_schema_sha256':sha256_file(dst/'response_schema.json'),
             'prompt_hashes':{n:sha256_file(dst/'prompts'/n) for n in ('system.txt','rag_user.txt')}}
    write_json(summary,'data/lr2_import_manifest.json')
    print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
