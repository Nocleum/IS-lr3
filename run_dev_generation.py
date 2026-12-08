import argparse
from src.lr3.config import load_config,load_endpoint
from src.lr3.generation import run_dev_generation
if __name__=='__main__':
    p=argparse.ArgumentParser(description='Run dev generation for RRF and RRF+CE; reuse LR2 Dense only if fully compatible')
    p.add_argument('--config',default='configs/lr3.yaml'); p.add_argument('--endpoint',default='endpoint.yaml')
    p.add_argument('--force-dense',action='store_true',help='Do not reuse LR2 baseline; rerun Dense (90 calls)')
    p.add_argument('--resume',default=None,help='Resume the same incomplete runs/<run_id> series')
    a=p.parse_args(); run_dev_generation(load_config(a.config),load_endpoint(a.endpoint),a.force_dense,a.resume)
