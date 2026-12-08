import json
from pathlib import Path
import pandas as pd
from src.lr3.data import load_inputs
from src.lr3.metrics import retrieval_summary
from src.lr3.utils import read_jsonl,write_json

if __name__=='__main__':
    path=Path('index/holdout_rankings.jsonl')
    if not path.exists(): raise SystemExit('Run build_holdout_rankings.py after selection first')
    _,_,_,holdout,_=load_inputs(); rows=read_jsonl(path)
    if len(rows)!=210: raise ValueError(f'Expected 210 holdout rankings, got {len(rows)}')
    summary={v:retrieval_summary(rows,holdout,v) for v in ('dense','bm25','rrf','rrf_ce')}
    for cid,row in {r['claim_id']:r for r in rows}.items():
        if {x['doc_id'] for x in row['lists']['rrf']}!={x['doc_id'] for x in row['lists']['rrf_ce']}:
            raise AssertionError(f'CE candidate set changed for {cid}')
    pd.DataFrame([{'variant':k,**v} for k,v in summary.items()]).to_csv('index/holdout_retrieval_metrics.csv',index=False)
    write_json(summary,'index/holdout_retrieval_metrics.json')
    print(json.dumps(summary,ensure_ascii=False,indent=2))
