from __future__ import annotations
import hashlib, json, os, random, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def sha256_file(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):
            h.update(chunk)
    return h.hexdigest()


def sha256_obj(obj):
    raw=json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':'),default=str).encode()
    return hashlib.sha256(raw).hexdigest()


def write_json(obj,path):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,ensure_ascii=False,indent=2,default=str)+'\n',encoding='utf-8')


def append_jsonl(path,obj):
    p=Path(path); p.parent.mkdir(parents=True,exist_ok=True)
    with open(p,'a',encoding='utf-8') as f:
        f.write(json.dumps(obj,ensure_ascii=False,default=str)+'\n')
        f.flush(); os.fsync(f.fileno())


def read_jsonl(path):
    rows=[]
    with open(path,encoding='utf-8') as f:
        for n,line in enumerate(f,1):
            if line.strip():
                try: rows.append(json.loads(line))
                except json.JSONDecodeError as e: raise ValueError(f'Bad JSONL {path}:{n}: {e}') from e
    return rows


def doc_sort_key(doc_id):
    try: return int(str(doc_id))
    except (TypeError,ValueError): raise ValueError(f'SciFact doc_id must be numeric, got {doc_id!r}')


def git_metadata(require_clean=False):
    try:
        commit=subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True,check=True).stdout.strip()
        dirty=subprocess.run(['git','status','--porcelain'],capture_output=True,text=True,check=True).stdout.strip()
        if require_clean and dirty: raise RuntimeError('Working tree is dirty; commit before official experiment.')
        return {'commit':commit,'dirty':bool(dirty)}
    except (FileNotFoundError,subprocess.CalledProcessError):
        if require_clean: raise RuntimeError('Git commit required before official experiment.')
        return {'commit':None,'dirty':None}


def package_versions():
    from importlib.metadata import version,PackageNotFoundError
    out={'python':sys.version.split()[0]}
    for name in ['numpy','pandas','sentence-transformers','transformers','torch','openai','mlflow']:
        try: out[name]=version(name)
        except PackageNotFoundError: out[name]=None
    return out


def verify_selection_commit(selection):
    """After selection.json is committed, require that commit's parent is the code commit selected on dev."""
    try:
        head=subprocess.run(['git','rev-parse','HEAD'],capture_output=True,text=True,check=True).stdout.strip()
        parent=subprocess.run(['git','rev-parse','HEAD^'],capture_output=True,text=True,check=True).stdout.strip()
    except (FileNotFoundError,subprocess.CalledProcessError) as exc:
        raise RuntimeError('Cannot verify the frozen selection commit; Git history is required.') from exc
    selected_code_commit=selection.get('git_commit')
    if not selected_code_commit or parent!=selected_code_commit:
        raise RuntimeError(
            'Holdout blocked: current HEAD must be the single commit that adds selection.json, '
            f'whose parent is the pre-selection code commit {selected_code_commit!r}; got parent {parent!r} '
            f'and HEAD {head!r}. Do not edit code/config after selecting on dev.'
        )
    if selection.get('git_worktree_dirty'):
        raise RuntimeError('Holdout blocked: selection was created from a dirty working tree.')
    return {'head':head,'parent':parent}


def mlflow_metric_name(name: str) -> str:
    """Return a metric key accepted by MLflow without changing source metric names."""
    import re
    value = str(name).replace('@', '_at_')
    value = re.sub(r'[^A-Za-z0-9_\-. :/]', '_', value)
    value = re.sub(r'_+', '_', value).strip(' .:/')
    if not value:
        raise ValueError(f"Invalid empty MLflow metric name derived from {name!r}")
    return value
