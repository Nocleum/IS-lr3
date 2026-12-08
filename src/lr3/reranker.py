from __future__ import annotations
import time
import numpy as np


def reorder_candidates(candidates,scores):
    if len(candidates)!=len(scores): raise ValueError('Candidate/score length mismatch')
    rows=[]
    for item,score in zip(candidates,scores):
        row=dict(item); row['score']=float(score); rows.append(row)
    rows.sort(key=lambda x:(-x['score'],int(x['doc_id'])))
    for rank,row in enumerate(rows,1): row['rank']=rank
    return rows


class CrossEncoderReranker:
    def __init__(self,config):
        import torch
        from transformers import AutoTokenizer,AutoModelForSequenceClassification
        rcfg=config['retrieval']; self.torch=torch
        self.name=rcfg.get('reranker_model','cross-encoder/ms-marco-MiniLM-L6-v2')
        self.revision=rcfg.get('reranker_revision')
        if not self.revision or str(self.revision).startswith('fill_'):
            raise RuntimeError('Pin retrieval.reranker_revision to the exact Hugging Face commit before official experiments; run python pin_reranker_revision.py.')
        requested=rcfg.get('reranker_device','auto')
        self.device=('cuda' if torch.cuda.is_available() else 'cpu') if requested=='auto' else requested
        if self.device.startswith('cuda') and not torch.cuda.is_available():
            raise RuntimeError('reranker_device requests CUDA but torch.cuda.is_available() is False')
        self.tokenizer=AutoTokenizer.from_pretrained(self.name,revision=self.revision)
        self.model=AutoModelForSequenceClassification.from_pretrained(self.name,revision=self.revision).eval().to(self.device)
        self.max_length=int(rcfg.get('reranker_max_length',512))
        self.batch_size=int(rcfg.get('reranker_batch_size',32))
        self.resolved_revision=getattr(self.model.config,'_commit_hash',None)
        if self.resolved_revision and self.resolved_revision != self.revision:
            raise RuntimeError(f'Reranker revision mismatch: requested {self.revision}, resolved {self.resolved_revision}')

    def rerank(self,claim,candidates,documents):
        t0=time.perf_counter()
        pairs=[]
        for item in candidates:
            doc=documents[str(item['doc_id'])]
            title=str(doc.get('title','') or '')
            abstract=doc.get('sentences',[]) or []
            if isinstance(abstract,str): abstract=[abstract]
            doc_text=title+'\n'+' '.join(str(s) for s in abstract)
            pairs.append((claim,doc_text))
        scores=[]
        for start in range(0,len(pairs),self.batch_size):
            batch=pairs[start:start+self.batch_size]
            encoded=self.tokenizer([x[0] for x in batch],[x[1] for x in batch],
                truncation='only_second',max_length=self.max_length,padding=True,return_tensors='pt')
            encoded={k:v.to(self.device) for k,v in encoded.items()}
            if self.device.startswith('cuda'): self.torch.cuda.synchronize()
            with self.torch.inference_mode():
                logits=self.model(**encoded).logits.reshape(-1)
            if self.device.startswith('cuda'): self.torch.cuda.synchronize()
            scores.extend(logits.detach().float().cpu().numpy().astype(np.float64).tolist())
        rows=[]
        for item,score in zip(candidates,scores):
            rows.append({'doc_id':str(item['doc_id']),'rrf_score':float(item['score']),
                         'dense_rank':item.get('dense_rank'),'bm25_rank':item.get('bm25_rank'),
                         'dense_contribution':item.get('dense_contribution'),
                         'bm25_contribution':item.get('bm25_contribution')})
        ranked=reorder_candidates(rows,scores)
        return ranked,time.perf_counter()-t0
