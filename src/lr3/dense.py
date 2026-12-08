from __future__ import annotations
import json, time
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
from .utils import read_jsonl,doc_sort_key,sha256_file


class DenseRetriever:
    def __init__(self, config):
        self.cfg=config
        self.vectors=np.load('index/vectors.npy',mmap_mode='r')
        self.doc_map=read_jsonl('index/doc_map.jsonl')
        self.doc_ids=[str(x['doc_id']) for x in self.doc_map]
        if len(self.doc_ids)!=self.vectors.shape[0]: raise ValueError('Dense index map/vector size mismatch')
        self.model=SentenceTransformer(config['retrieval']['model'],
            revision=config['retrieval'].get('revision','main'),device='cpu')
        self.model.max_seq_length=int(config['retrieval'].get('max_seq_length',512))
        self.prefix=str(config['retrieval'].get('query_instruction',''))
        self.normalize=bool(config['retrieval'].get('normalize_embeddings',True))

    def search(self,claim,top_k=20):
        t0=time.perf_counter()
        q=self.model.encode([self.prefix+claim],batch_size=1,show_progress_bar=False,
            convert_to_numpy=True,normalize_embeddings=self.normalize,device='cpu').astype(np.float32)[0]
        encode_s=time.perf_counter()-t0
        t1=time.perf_counter()
        scores=np.asarray(self.vectors @ q,dtype=np.float64)
        # Lexicographic ordering: descending cosine, then ascending numeric doc_id.
        ids_numeric=np.asarray([doc_sort_key(x) for x in self.doc_ids],dtype=np.int64)
        order=np.lexsort((ids_numeric,-scores))[:top_k]
        search_s=time.perf_counter()-t1
        results=[{'doc_id':self.doc_ids[int(ix)],'score':float(scores[int(ix)]),'rank':rank}
                 for rank,ix in enumerate(order,1)]
        return results,{'query_encode_s':encode_s,'dense_search_s':search_s,'dense_total_s':encode_s+search_s}
