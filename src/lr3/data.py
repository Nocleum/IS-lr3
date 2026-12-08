from __future__ import annotations
import json
from pathlib import Path
from .utils import read_jsonl,sha256_file


def load_inputs():
    required=['data/corpus.jsonl','data/claims_dev_labeled.jsonl','data/splits.json','data/manifest.json',
              'data/lr2_import_manifest.json','index/documents.jsonl','index/vectors.npy','index/doc_map.jsonl',
              'index/rankings.jsonl','index/passport.json','index/manifest.json']
    missing=[x for x in required if not Path(x).exists()]
    if missing: raise FileNotFoundError('Import LR2 artifacts first; missing: '+', '.join(missing))
    # Verify the original LR2 data/index checksums every time inputs are loaded,
    # not only during the one-time import. This prevents a stale manifest from
    # masking changed corpus rows, dense vectors or sentence mappings.
    data_manifest=json.loads(Path('data/manifest.json').read_text(encoding='utf-8'))
    for rel,info in data_manifest.get('output_files',{}).items():
        path=Path('data')/rel
        if path.exists() and info.get('sha256') and sha256_file(path)!=info['sha256']:
            raise ValueError(f'LR2 data manifest SHA-256 mismatch: {path}')
    index_manifest=json.loads(Path('index/manifest.json').read_text(encoding='utf-8'))
    for filename,key in (('vectors.npy','vectors_sha256'),('doc_map.jsonl','doc_map_sha256'),
                         ('documents.jsonl','documents_sha256'),('rankings.jsonl','rankings_sha256')):
        expected=index_manifest.get(key)
        path=Path('index')/filename
        if expected and sha256_file(path)!=expected:
            raise ValueError(f'LR2 index manifest SHA-256 mismatch: {path}')
    dense_passport=json.loads(Path('index/passport.json').read_text(encoding='utf-8'))
    if dense_passport.get('vectors_sha256') and sha256_file('index/vectors.npy')!=dense_passport['vectors_sha256']:
        raise ValueError('Dense embedding matrix does not match index/passport.json')

    corpus=read_jsonl('data/corpus.jsonl')
    claims=read_jsonl('data/claims_dev_labeled.jsonl')
    split=json.loads(Path('data/splits.json').read_text(encoding='utf-8'))
    docs_list=read_jsonl('index/documents.jsonl')
    if [str(x['doc_id']) for x in corpus] != [str(x['doc_id']) for x in docs_list]:
        raise ValueError('SciFact corpus and dense-index document order differ')
    docs={str(x['doc_id']):x for x in docs_list}
    by_id={str(c['id']):c for c in claims}
    dev_ids=[str(x) for x in split['dev_ids']]
    holdout_ids=[str(x) for x in split['holdout_ids']]
    if len(corpus)!=5183 or len(docs)!=5183: raise ValueError('SciFact index/corpus must have exactly 5183 documents')
    if len(dev_ids)!=90 or len(holdout_ids)!=210: raise ValueError('LR2 split must remain 90 dev / 210 holdout')
    if set(dev_ids)&set(holdout_ids): raise ValueError('Dev and holdout overlap')
    if set(dev_ids)|set(holdout_ids) != set(by_id): raise ValueError('Split IDs do not cover the claims_dev labels exactly')
    dev=[by_id[x] for x in dev_ids]; hold=[by_id[x] for x in holdout_ids]
    qdev=sum(c.get('gold_label') in ('SUPPORT','CONTRADICT') for c in dev)
    qhold=sum(c.get('gold_label') in ('SUPPORT','CONTRADICT') for c in hold)
    if (qdev,qhold)!=(60,128): raise ValueError(f'Expected Q+ sizes 60/128, got {qdev}/{qhold}')
    return corpus,docs,dev,hold,split


def evidence_by_doc(claim):
    out={}
    for doc_id,items in (claim.get('evidence') or {}).items():
        for item in items:
            label=item.get('label')
            rationale=item.get('rationale') or item.get('sentences') or []
            rationale=[int(x) for x in rationale]
            if label and rationale: out.setdefault(str(doc_id),[]).append({'label':label,'rationale':rationale})
    return out


def relevant_docs(claim): return set(evidence_by_doc(claim))


def contains_rationale(transmitted,claim):
    actual={str(d['doc_id']):{int(s['sentence_id']) for s in d.get('sentences',[])} for d in transmitted}
    for doc_id,golds in evidence_by_doc(claim).items():
        have=actual.get(doc_id,set())
        for gold in golds:
            if set(gold['rationale']).issubset(have): return True
    return False
