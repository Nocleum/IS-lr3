import argparse
from src.lr3.config import load_config
from src.lr3.retrieval import run_retrieval
if __name__=='__main__':
    p=argparse.ArgumentParser(description='Build holdout retrieval lists only after frozen dev selection')
    p.add_argument('--config',default='configs/lr3.yaml'); p.add_argument('--resume',action='store_true')
    a=p.parse_args()
    try:
        run_retrieval('holdout',load_config(a.config),a.resume)
    except Exception as exc:
        import json
        from pathlib import Path
        from src.lr3.utils import write_json,utc_now
        pointer=Path('index')/'holdout_retrieval_run.json'
        if pointer.exists():
            info=json.loads(pointer.read_text(encoding='utf-8'))
            run_dir=Path('runs')/info['run_id']
            meta_path=run_dir/'metadata.json'
            if meta_path.exists():
                meta=json.loads(meta_path.read_text(encoding='utf-8'))
                meta.update({'status':'failed','ended_at':utc_now(),'last_error':repr(exc)})
                write_json(meta,meta_path)
                (run_dir/'error.txt').write_text(repr(exc)+'\n',encoding='utf-8')
        raise
