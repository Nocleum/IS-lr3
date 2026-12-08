import argparse
from src.lr3.config import load_config,load_endpoint
from src.lr3.holdout import run_holdout
if __name__=='__main__':
    p=argparse.ArgumentParser(description='One-shot holdout generation: Dense vs dev-selected alternative (420 calls)')
    p.add_argument('--config',default='configs/lr3.yaml'); p.add_argument('--endpoint',default='endpoint.yaml')
    p.add_argument('--resume',default=None)
    a=p.parse_args(); run_holdout(load_config(a.config),load_endpoint(a.endpoint),a.resume)
