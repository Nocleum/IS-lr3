import math
from src.lr3.bm25 import BM25Index,tokenize
from src.lr3.rrf import reciprocal_rank_fusion

if __name__=='__main__':
    docs=[{'doc_id':'10','title':'','sentences':['ALDH1 ALDH1 common']},
          {'doc_id':'20','title':'','sentences':['ALDH1 common']},
          {'doc_id':'30','title':'','sentences':['rare rare common']}]
    idx=BM25Index(docs,1.2,.75)
    got,_=idx.search('ALDH1 aldh1')
    idf=math.log(1+(3-2+.5)/(2+.5)); avgdl=8/3
    expected=idf*(2*2.2)/(2+1.2*(.25+.75*3/avgdl))
    assert got[0]['doc_id']=='10' and math.isclose(got[0]['score'],expected,rel_tol=1e-12)
    assert idx.search('notpresent')[0]==[]
    assert tokenize('ALDH1 IL-6')==['aldh1','il','6']
    fused=reciprocal_rank_fusion([{'doc_id':'1'},{'doc_id':'2'}],[{'doc_id':'3'},{'doc_id':'2'}])
    assert fused[0]['doc_id']=='2'
    print('BM25 manual score / repeated token / no-match / RRF toy example: OK')
