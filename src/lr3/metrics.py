from __future__ import annotations
import numpy as np
from .data import relevant_docs,evidence_by_doc


def retrieval_metric(found,claim,k):
    rel=relevant_docs(claim); ids=[str(x['doc_id']) for x in found[:k]]
    intersection=set(ids)&rel
    first=next((i+1 for i,d in enumerate(ids) if d in rel),None)
    return {'hit':int(bool(intersection)),'recall':len(intersection)/len(rel) if rel else None,'rr':1.0/first if first else 0.0}


def retrieval_summary(rows,claims,variant):
    qplus=[c for c in claims if c.get('gold_label') in ('SUPPORT','CONTRADICT')]
    byid={str(r['claim_id']):r for r in rows}
    metrics={}
    for k in (3,20):
        values=[retrieval_metric(byid[str(c['id'])]['lists'][variant],c,k) for c in qplus]
        metrics[f'hit@{k}']=float(np.mean([x['hit'] for x in values])) if values else None
        metrics[f'recall@{k}']=float(np.mean([x['recall'] for x in values])) if values else None
        metrics[f'mrr@{k}']=float(np.mean([x['rr'] for x in values])) if values else None
    metrics['n_q_plus']=len(qplus)
    return metrics


def correct_citation(parsed,claim):
    if not isinstance(parsed,dict) or parsed.get('label')!=claim.get('gold_label'): return False
    doc_id=parsed.get('doc_id')
    if doc_id is None: return False
    cited=set(parsed.get('sentences',[]))
    return any(set(x['rationale']).issubset(cited) for x in evidence_by_doc(claim).get(str(doc_id),[]))


def validate_response(raw,variant,transmitted):
    import json
    out={'parsed_json':None,'parse_status':'invalid_json','validation_errors':[],
         'citation_valid':None,'label_parse_valid':False}
    try: obj=json.loads(raw)
    except Exception as e:
        out['validation_errors']=[f'JSON parse error: {e}']; return out
    out['parsed_json']=obj
    keys={'label','doc_id','sentences'}
    if not isinstance(obj,dict) or set(obj)!=keys:
        out['parse_status']='invalid_structure'; out['validation_errors']=['Expected exactly label, doc_id, sentences']; return out
    if obj['label'] not in ('SUPPORT','CONTRADICT','NOINFO'):
        out['parse_status']='invalid_label'; out['validation_errors']=['Unknown label']; return out
    if obj['doc_id'] is not None and not isinstance(obj['doc_id'],str):
        out['parse_status']='invalid_doc_id'; out['validation_errors']=['doc_id must be string or null']; return out
    if not isinstance(obj['sentences'],list) or any(type(x) is not int for x in obj['sentences']):
        out['parse_status']='invalid_sentences'; out['validation_errors']=['sentences must be an integer array']; return out

    # A parsed label is evaluated by Accuracy independently of its citation quality.
    # The assignment explicitly scores Accuracy by label, while link correctness is a separate metric.
    out['label_parse_valid']=True
    if obj['label']=='NOINFO':
        if obj['doc_id'] is not None or obj['sentences']:
            out['parse_status']='invalid_citation'; out['citation_valid']=False
            out['validation_errors']=['NOINFO requires null doc_id and empty sentences']; return out
        out['parse_status']='valid'; out['citation_valid']=True; return out
    sent_map={str(d['doc_id']):{int(s['sentence_id']) for s in d.get('sentences',[])} for d in transmitted}
    if obj['doc_id'] is None or obj['doc_id'] not in sent_map or not obj['sentences'] or any(x<0 for x in obj['sentences']) or not set(obj['sentences']).issubset(sent_map.get(obj['doc_id'],set())):
        out['parse_status']='invalid_citation'; out['citation_valid']=False
        out['validation_errors']=['Positive verdict must cite a transmitted doc_id and only transmitted sentence IDs']
        return out
    out['parse_status']='valid'; out['citation_valid']=True
    return out


def answer_summary(results):
    n=len(results); correct=sum(bool(r.get('correct_label')) for r in results)
    recalls={}
    for label in ('SUPPORT','CONTRADICT','NOINFO'):
        subset=[r for r in results if r.get('gold_label')==label]
        recalls[label]=sum(bool(r.get('correct_label')) for r in subset)/len(subset) if subset else None
    positive=[r for r in results if r.get('gold_label') in ('SUPPORT','CONTRADICT')]
    return {'n':n,'accuracy':correct/n if n else None,'class_recall':recalls,
            'correct_citation_fraction_positive':sum(bool(r.get('correct_citation')) for r in positive)/len(positive) if positive else None,
            'rationale_transmitted_fraction_positive':sum(bool(r.get('rationale_transmitted')) for r in positive)/len(positive) if positive else None,
            'parse_errors':sum(not r.get('label_parse_valid',False) and r.get('status')!='api_error' for r in results),
            'citation_validation_errors':sum(r.get('parse_status')=='invalid_citation' for r in results),
            'prompt_token_budget_violations':sum(r.get('status')=='prompt_token_budget_violation' for r in results),
            'api_errors':sum(r.get('status')=='api_error' for r in results)}
