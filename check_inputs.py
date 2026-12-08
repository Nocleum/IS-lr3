from src.lr3.data import load_inputs
from src.lr3.utils import sha256_file
from pathlib import Path
import json, numpy as np

if __name__=='__main__':
    corpus,docs,dev,hold,split=load_inputs()
    v=np.load('index/vectors.npy',mmap_mode='r')
    assert len(corpus)==len(docs)==len(v)==5183
    assert len(dev)==90 and len(hold)==210
    legacy={r['claim_id']:r for r in __import__('src.lr3.utils',fromlist=['read_jsonl']).read_jsonl('index/rankings.jsonl')}
    assert len(legacy)==90 and set(legacy)=={str(x) for x in split['dev_ids']}
    manifest=json.loads(Path('data/manifest.json').read_text(encoding='utf-8'))
    print({'corpus':len(corpus),'vectors':list(v.shape),'dev':len(dev),'holdout':len(hold),
           'qplus_dev':sum(c['gold_label'] in ('SUPPORT','CONTRADICT') for c in dev),
           'qplus_holdout':sum(c['gold_label'] in ('SUPPORT','CONTRADICT') for c in hold),
           'dense_vectors_sha256':sha256_file('index/vectors.npy'),
           'scifact_archive_sha256':manifest.get('archive_sha256')})
