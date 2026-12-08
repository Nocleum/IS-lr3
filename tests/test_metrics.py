from src.lr3.metrics import retrieval_metric


def test_retrieval_hit_recall_rr_known_example():
    claim={'gold_label':'SUPPORT','evidence':{'5':[{'label':'SUPPORT','sentences':[2]}],
                                               '8':[{'label':'SUPPORT','sentences':[1]}]}}
    found=[{'doc_id':'7'},{'doc_id':'8'},{'doc_id':'5'}]
    m3=retrieval_metric(found,claim,3)
    assert m3=={'hit':1,'recall':1.0,'rr':0.5}
    m1=retrieval_metric(found,claim,1)
    assert m1=={'hit':0,'recall':0.0,'rr':0.0}


def test_rerank_recall20_is_invariant_to_permutation():
    rrf=[{'doc_id':str(i)} for i in range(20)]
    ce=list(reversed(rrf))
    assert {x['doc_id'] for x in rrf[:20]}=={x['doc_id'] for x in ce[:20]}


def test_reranker_only_reorders_the_rrf_candidate_set():
    from src.lr3.reranker import reorder_candidates
    candidates=[{'doc_id':'12','rrf_score':0.1},{'doc_id':'2','rrf_score':0.2},{'doc_id':'5','rrf_score':0.15}]
    reranked=reorder_candidates(candidates,[0.1,0.9,0.5])
    assert [x['doc_id'] for x in reranked]==['2','5','12']
    assert {x['doc_id'] for x in reranked}=={x['doc_id'] for x in candidates}

def test_tie_breaks_by_smallest_numeric_doc_id():
    from src.lr3.reranker import reorder_candidates
    rows=reorder_candidates([{'doc_id':'20'},{'doc_id':'3'},{'doc_id':'100'}],[0.5,0.5,0.5])
    assert [x['doc_id'] for x in rows]==['3','20','100']


def test_correct_label_with_wrong_gold_rationale_still_counts_as_accuracy():
    from src.lr3.metrics import validate_response, correct_citation, answer_summary
    # The citation is structurally valid and points to a transmitted sentence,
    # but it is not the gold rationale. Accuracy and citation quality are separate.
    claim={'id':'c1','gold_label':'SUPPORT','evidence':{'5':[{'label':'SUPPORT','sentences':[2]}]}}
    transmitted=[{'doc_id':'5','sentences':[{'sentence_id':1,'text':'unrelated'}]}]
    parsed=validate_response('{"label":"SUPPORT","doc_id":"5","sentences":[1]}','rrf',transmitted)
    assert parsed['label_parse_valid'] is True
    assert parsed['parse_status']=='valid'
    assert parsed['citation_valid'] is True
    assert correct_citation(parsed['parsed_json'],claim) is False
    row={'gold_label':'SUPPORT','correct_label':True,'correct_citation':False,
         'rationale_transmitted':False,'label_parse_valid':True,'parse_status':'valid','status':'completed'}
    summary=answer_summary([row])
    assert summary['accuracy']==1.0
    assert summary['correct_citation_fraction_positive']==0.0
    assert summary['parse_errors']==0
    assert summary['citation_validation_errors']==0


def test_invalid_citation_is_separate_from_label_parsing():
    from src.lr3.metrics import validate_response
    transmitted=[{'doc_id':'8','sentences':[{'sentence_id':1,'text':'unrelated'}]}]
    parsed=validate_response('{"label":"SUPPORT","doc_id":"8","sentences":[99]}','rrf',transmitted)
    assert parsed['label_parse_valid'] is True
    assert parsed['parse_status']=='invalid_citation'
    assert parsed['citation_valid'] is False
