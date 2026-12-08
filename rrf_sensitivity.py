from __future__ import annotations
import argparse, json
from pathlib import Path
import pandas as pd
from src.lr3.config import load_config
from src.lr3.data import load_inputs
from src.lr3.metrics import retrieval_summary
from src.lr3.rrf import reciprocal_rank_fusion
from src.lr3.utils import read_jsonl, write_json


def main():
    p=argparse.ArgumentParser(description='Recompute RRF with a different constant using saved dev lists; no encoder/LLM calls')
    p.add_argument('--constant',type=float,default=1.0)
    p.add_argument('--claim-id',default=None,help='Optionally print this claim top-20 at the original and alternative constant')
    a=p.parse_args()
    if a.constant<=0: raise SystemExit('--constant must be positive')
    ranking_path=Path('index/dev_rankings.jsonl')
    if not ranking_path.exists(): raise SystemExit('Run build_dev_rankings.py first')
    _,_,dev,_,_=load_inputs()
    rows=read_jsonl(ranking_path)
    altered=[]
    for row in rows:
        fused=reciprocal_rank_fusion(row['lists']['dense'],row['lists']['bm25'],
            depth=20,constant=a.constant,top_k=20)
        changed=dict(row); changed['lists']=dict(row['lists']); changed['lists']['rrf_alt']=fused
        altered.append(changed)
    metrics=retrieval_summary(altered,dev,'rrf_alt')
    original=retrieval_summary(rows,dev,'rrf')
    by_old={str(r['claim_id']):r for r in rows}; by_new={str(r['claim_id']):r for r in altered}
    changed_top3=sum([ [x['doc_id'] for x in by_old[cid]['lists']['rrf'][:3]] !=
                       [x['doc_id'] for x in by_new[cid]['lists']['rrf_alt'][:3]] for cid in by_old ])
    result={'split':'dev_only_sensitivity_not_used_for_selection','original_constant':60,
            'alternative_constant':a.constant,'original_rrf':original,'alternative_rrf':metrics,
            'claims_with_changed_top3':changed_top3,'llm_calls':0}
    out=Path('reports/generated'); out.mkdir(parents=True,exist_ok=True)
    write_json(result,out/f'rrf_sensitivity_c{str(a.constant).replace(".","_")}.json')
    pd.DataFrame([{'constant':60,**original},{'constant':a.constant,**metrics}]).to_csv(
        out/f'rrf_sensitivity_c{str(a.constant).replace(".","_")}.csv',index=False)
    if a.claim_id is not None:
        cid=str(a.claim_id)
        if cid not in by_old: raise SystemExit(f'Claim {cid} is not in dev rankings')
        print(json.dumps({'claim_id':cid,'constant_60':by_old[cid]['lists']['rrf'],
                          f'constant_{a.constant}':by_new[cid]['lists']['rrf_alt']},ensure_ascii=False,indent=2))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
