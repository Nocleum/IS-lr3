import math
from src.lr3.bm25 import BM25Index,tokenize


def test_tokenizer_keeps_alphanumeric_and_splits_hyphens():
    assert tokenize('ALDH1 and IL-6')==['aldh1','and','il','6']


def test_lucene_bm25_manual_three_document_example_and_duplicate_query_term():
    docs=[
        {'doc_id':'10','title':'','sentences':['ALDH1 ALDH1 common']},
        {'doc_id':'20','title':'','sentences':['ALDH1 common']},
        {'doc_id':'30','title':'','sentences':['rare rare common']},
    ]
    idx=BM25Index(docs,k1=1.2,b=.75)
    results,_=idx.search('ALDH1 aldh1',top_k=20)
    idf=math.log(1+(3-2+.5)/(2+.5))
    avgdl=8/3
    d1=idf*((2*(1.2+1))/(2+1.2*(1-.75+.75*(3/avgdl))))
    d2=idf*((1*(1.2+1))/(1+1.2*(1-.75+.75*(2/avgdl))))
    assert [r['doc_id'] for r in results]==['10','20']
    assert math.isclose(results[0]['score'],d1,rel_tol=1e-12)
    assert math.isclose(results[1]['score'],d2,rel_tol=1e-12)
    # A query with no matching token returns an empty list rather than zero-score documents.
    empty,_=idx.search('xylophone',top_k=20)
    assert empty==[]
