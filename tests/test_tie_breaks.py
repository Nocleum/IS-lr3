from src.lr3.utils import doc_sort_key

def test_numeric_doc_id_tie_break():
    assert sorted(['100','20','3'],key=doc_sort_key)==['3','20','100']
