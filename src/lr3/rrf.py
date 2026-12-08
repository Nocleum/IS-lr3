from __future__ import annotations
from .utils import doc_sort_key


def reciprocal_rank_fusion(dense, bm25, depth=20, constant=60, top_k=20):
    """Fuse ranked doc-ID lists; absent docs receive zero contribution."""
    dense_rank={str(x['doc_id']):int(i) for i,x in enumerate(dense[:depth],1)}
    bm25_rank={str(x['doc_id']):int(i) for i,x in enumerate(bm25[:depth],1)}
    candidates=set(dense_rank)|set(bm25_rank)
    rows=[]
    for doc_id in candidates:
        dr=dense_rank.get(doc_id); br=bm25_rank.get(doc_id)
        dc=1.0/(constant+dr) if dr is not None else 0.0
        bc=1.0/(constant+br) if br is not None else 0.0
        rows.append({'doc_id':doc_id,'dense_rank':dr,'bm25_rank':br,
                     'dense_contribution':dc,'bm25_contribution':bc,'score':dc+bc})
    rows.sort(key=lambda x:(-x['score'],doc_sort_key(x['doc_id'])))
    for rank,row in enumerate(rows[:top_k],1): row['rank']=rank
    return rows[:top_k]
