from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
from src.lr3.config import load_config
from src.lr3.data import load_inputs,relevant_docs
from src.lr3.metrics import retrieval_metric,retrieval_summary
from src.lr3.utils import read_jsonl,write_json,git_metadata,sha256_file


def main():
    cfg=load_config()
    ranking_file=Path('index/dev_rankings.jsonl')
    if not ranking_file.exists(): raise SystemExit('Run python build_dev_rankings.py first')
    _,_,dev,_,_=load_inputs()
    rows=read_jsonl(ranking_file)
    if len(rows)!=90: raise ValueError(f'Expected 90 dev rankings, got {len(rows)}')
    byid={str(r['claim_id']):r for r in rows}
    qplus=[c for c in dev if c.get('gold_label') in ('SUPPORT','CONTRADICT')]
    variants=['dense','bm25','rrf','rrf_ce']
    summary=[]; per_query=[]
    for variant in variants:
        m=retrieval_summary(rows,dev,variant)
        summary.append({'variant':variant,**{k:v for k,v in m.items() if k!='n_q_plus'}})
        for c in qplus:
            record=byid[str(c['id'])]
            item={'claim_id':str(c['id']),'gold_label':c['gold_label'],'variant':variant}
            for k in (3,20): item.update({f'{name}@{k}':value for name,value in retrieval_metric(record['lists'][variant],c,k).items()})
            per_query.append(item)
    # CE is a permutation of RRF's candidate set: recall@20 must remain exactly identical.
    for r in rows:
        a={x['doc_id'] for x in r['lists']['rrf'][:20]}; b={x['doc_id'] for x in r['lists']['rrf_ce'][:20]}
        if a!=b: raise AssertionError(f'CE candidate set changed for claim {r["claim_id"]}')
    pd.DataFrame(summary).to_csv('index/dev_retrieval_metrics.csv',index=False)
    pd.DataFrame(per_query).to_csv('index/dev_retrieval_per_claim.csv',index=False)

    complement=[]
    for depth in (3,20):
        groups={'both':[],'dense_only':[],'bm25_only':[],'neither':[]}
        for c in qplus:
            r=byid[str(c['id'])]
            dense_hit=bool({x['doc_id'] for x in r['lists']['dense'][:depth]} & relevant_docs(c))
            bm25_hit=bool({x['doc_id'] for x in r['lists']['bm25'][:depth]} & relevant_docs(c))
            key='both' if dense_hit and bm25_hit else 'dense_only' if dense_hit else 'bm25_only' if bm25_hit else 'neither'
            rrf_hit=bool({x['doc_id'] for x in r['lists']['rrf'][:3]} & relevant_docs(c))
            groups[key].append(rrf_hit)
        for group,flags in groups.items():
            complement.append({'depth':depth,'group':group,'n_claims':len(flags),
                               'rrf_preserved_relevant_in_top3':sum(flags),
                               'rrf_preservation_fraction':sum(flags)/len(flags) if flags else None})
    pd.DataFrame(complement).to_csv('index/dev_complementarity.csv',index=False)

    timing=[]
    timing_keys=['query_encode_s','dense_search_s','dense_total_s','bm25_s','rrf_s','rerank_s']
    for key in timing_keys:
        vals=[float(r['timings'][key]) for r in rows]
        timing.append({'stage':key,'n_queries':len(vals),'median_s':pd.Series(vals).median(),
                       'min_s':min(vals),'max_s':max(vals),'mean_s':pd.Series(vals).mean()})
    pd.DataFrame(timing).to_csv('index/dev_search_timing.csv',index=False)
    passport=json.loads(Path('index/dev_retrieval_manifest.json').read_text(encoding='utf-8'))
    selection_inputs={'dev_retrieval_metrics_sha256':sha256_file('index/dev_retrieval_metrics.csv'),
                      'dev_complementarity_sha256':sha256_file('index/dev_complementarity.csv'),
                      'timing_sha256':sha256_file('index/dev_search_timing.csv'),
                      'rankings_sha256':passport['rankings_sha256'],
                      'config_sha256':sha256_file('configs/lr3.yaml')}
    write_json({'metrics':summary,'selection_inputs':selection_inputs},'index/dev_evaluation.json')
    print(json.dumps({'metrics':summary,'complementarity':complement,'timing':timing},ensure_ascii=False,indent=2))

if __name__=='__main__': main()
