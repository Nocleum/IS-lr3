from pathlib import Path
import yaml


def load_config(path='configs/lr3.yaml'):
    cfg=yaml.safe_load(Path(path).read_text(encoding='utf-8'))
    if not isinstance(cfg,dict): raise ValueError('Config must be a YAML mapping')
    return cfg


def load_endpoint(path='endpoint.yaml'):
    ep=yaml.safe_load(Path(path).read_text(encoding='utf-8'))
    if ep.get('api_key_env'):
        import os
        env=ep['api_key_env']
        ep['api_key']=os.getenv(env)
        if not ep['api_key']: raise ValueError(f'Missing API key env variable {env}')
    if not ep.get('api_key'): ep['api_key']='none'
    if not ep.get('base_url') or not ep.get('model'): raise ValueError('endpoint.yaml needs base_url and model')
    return ep
