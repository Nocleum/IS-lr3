from __future__ import annotations
import math, re, time
from collections import Counter, defaultdict
import numpy as np

TOKEN_PATTERN=re.compile(r'[a-z0-9]+')


def tokenize(text):
    return TOKEN_PATTERN.findall(str(text).lower())


def document_text(doc):
    abstract=doc.get('sentences',doc.get('abstract',[])) or []
    if isinstance(abstract,str): abstract=[abstract]
    return str(doc.get('title','') or '')+'\n'+' '.join(str(s) for s in abstract)


class BM25Index:
    """BM25 with the Lucene IDF variant, k1=1.2, b=0.75 by default."""
    def __init__(self, documents, k1=1.2, b=0.75):
        self.documents=list(documents); self.k1=float(k1); self.b=float(b)
        self.doc_ids=[str(d['doc_id']) for d in self.documents]
        if len(set(self.doc_ids))!=len(self.doc_ids): raise ValueError('Duplicate doc_id in BM25 corpus')
        self.tokens=[tokenize(document_text(d)) for d in self.documents]
        self.lengths=np.asarray([len(x) for x in self.tokens],dtype=np.float64)
        self.n=len(self.documents)
        self.avgdl=float(self.lengths.mean()) if self.n else 0.0
        self.postings=defaultdict(list)
        self.df=Counter()
        for row,tokens in enumerate(self.tokens):
            tf=Counter(tokens)
            for term,freq in tf.items():
                self.postings[term].append((row,int(freq)))
                self.df[term]+=1

    def idf(self,term):
        n_t=self.df.get(term,0)
        # Lucene BM25Similarity IDF: log(1 + (N - df + 0.5)/(df + 0.5))
        return math.log1p((self.n-n_t+0.5)/(n_t+0.5))

    def search(self,query,top_k=20):
        started=time.perf_counter()
        terms=list(dict.fromkeys(tokenize(query)))  # query term repeated twice counts once
        scores=defaultdict(np.float64)
        for term in terms:
            plist=self.postings.get(term,())
            if not plist: continue
            idf=np.float64(self.idf(term))
            for row,tf_int in plist:
                tf=np.float64(tf_int); dl=np.float64(self.lengths[row])
                norm=np.float64(1.0-self.b+self.b*(dl/np.float64(self.avgdl))) if self.avgdl else np.float64(1.0)
                score=idf*((tf*(self.k1+1.0))/(tf+self.k1*norm))
                scores[row]+=np.float64(score)
        positive=[(row,float(score)) for row,score in scores.items() if score>0.0]
        positive.sort(key=lambda x:(-x[1],int(self.doc_ids[x[0]])))
        results=[{'doc_id':self.doc_ids[row],'score':float(score),'rank':rank}
                 for rank,(row,score) in enumerate(positive[:top_k],1)]
        return results,time.perf_counter()-started
