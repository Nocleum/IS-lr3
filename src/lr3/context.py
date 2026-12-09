from __future__ import annotations
from pathlib import Path


class ChatTokenCounter:
    def __init__(self,tokenizer_name):
        from transformers import AutoTokenizer
        self.tokenizer=AutoTokenizer.from_pretrained(tokenizer_name)
        self.exact=bool(getattr(self.tokenizer,'chat_template',None))
        self.mode='chat_template' if self.exact else 'tokenizer_serialized_fallback'

    def count(self, messages):
        if self.exact:
            ids = self.tokenizer.apply_chat_template(
                messages,
                tokenize=True,
                add_generation_prompt=True,
            )

            # BatchEncoding: извлекаем именно token IDs,
            # а не количество сообщений.
            if hasattr(ids, "input_ids"):
                ids = ids["input_ids"]

            if hasattr(ids, "tolist"):
                ids = ids.tolist()

            if ids and isinstance(ids[0], list):
                ids = ids[0]

            return len(ids)

        text = "\n".join(
            f"{m['role'].upper()}: {m['content']}" for m in messages
        ) + "\nASSISTANT:"

        if self.tokenizer is not None:
            return len(
                self.tokenizer(
                    text,
                    add_special_tokens=True,
                    truncation=False,
                )["input_ids"]
            )

        return max(1, (len(text) + 2) // 3)

def _system(): return Path('prompts/system.txt').read_text(encoding='utf-8').strip()
def _user_template(): return Path('prompts/rag_user.txt').read_text(encoding='utf-8').strip()


def render_context(transmitted):
    blocks=[]
    for doc in transmitted:
        lines=[f"DOC_ID: {doc['doc_id']}",f"TITLE: {doc.get('title','')}"]
        for sent in doc.get('sentences',[]): lines.append(f"[{int(sent['sentence_id'])}] {sent['text']}")
        blocks.append('\n'.join(lines))
    return '\n\n'.join(blocks) if blocks else '[No evidence documents were retrieved or fit the prompt budget.]'


def make_messages(claim,transmitted):
    user=_user_template().format(claim=claim,context=render_context(transmitted))
    return [{'role':'system','content':_system()},{'role':'user','content':user}]


def build_context(claim,found,documents,counter,budget=2048):
    transmitted=[]
    if counter.exact: pass
    messages=make_messages(claim,transmitted)
    base_tokens=counter.count(messages)
    if base_tokens>budget: raise ValueError(f'Claim + instructions need {base_tokens} tokens > budget {budget}')
    stop=False
    for hit in found:
        if stop: break
        doc_id=str(hit['doc_id']); doc=documents.get(doc_id)
        if doc is None: continue
        candidate={'doc_id':doc_id,'title':doc.get('title',''),'sentences':[]}
        for sent_id,sentence in enumerate(doc.get('sentences',[])):
            candidate['sentences'].append({'sentence_id':sent_id,'text':str(sentence)})
            n=counter.count(make_messages(claim,transmitted+[candidate]))
            if n>budget:
                candidate['sentences'].pop(); stop=True; break
        if candidate['sentences']: transmitted.append(candidate)
        elif doc.get('sentences'): stop=True
    messages=make_messages(claim,transmitted)
    n=counter.count(messages)
    if n>budget: raise AssertionError(f'Context builder exceeded budget: {n}>{budget}')
    return transmitted,messages,n
