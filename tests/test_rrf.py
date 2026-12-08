from src.lr3.rrf import reciprocal_rank_fusion


def test_document_in_both_lists_beats_first_in_only_one():
    dense=[{'doc_id':'1','score':.9},{'doc_id':'2','score':.8}]
    bm25=[{'doc_id':'3','score':5.0},{'doc_id':'2','score':4.0}]
    fused=reciprocal_rank_fusion(dense,bm25,depth=20,constant=60,top_k=20)
    assert fused[0]['doc_id']=='2'
    row=fused[0]
    assert row['dense_rank']==2 and row['bm25_rank']==2
    assert row['dense_contribution']==1/62
    assert row['bm25_contribution']==1/62


def test_rrf_missing_method_contribution_is_zero():
    dense=[{'doc_id':'7','score':1.0}]
    fused=reciprocal_rank_fusion(dense,[],depth=20,constant=60,top_k=20)
    assert fused[0]['bm25_rank'] is None
    assert fused[0]['bm25_contribution']==0.0
