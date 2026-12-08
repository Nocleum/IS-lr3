from __future__ import annotations
import json, time
from openai import OpenAI
from .metrics import validate_response,correct_citation
from .data import contains_rationale


def make_client(endpoint,timeout=300):
    return OpenAI(base_url=endpoint['base_url'],api_key=endpoint.get('api_key','none'),
                  timeout=float(timeout),max_retries=0)


def call_one(client,model,schema,claim,variant,ranking,context,budget,max_tokens,temperature):
    started=time.perf_counter()
    record={'claim_id':str(claim['id']),'claim':claim['claim'],'gold_label':claim.get('gold_label'),
            'variant':variant,'retrieval_top20':ranking['lists'][variant],
            'transmitted':context['transmitted'],'prompt':None,'prompt_tokens':context['prompt_tokens'],
            'search_timings':ranking['timings'],'generation_time_seconds':None,
            'raw_response':None,'parsed_json':None,'parse_status':'not_called',
            'validation_errors':[],'status':'running','predicted_label':None,'correct_label':False,
            'citation_valid':None,'correct_citation':False,
            'rationale_transmitted':bool(context['rationale_transmitted']),
            'api_usage_prompt_tokens':None,'api_usage_completion_tokens':None,
            'prompt_token_mismatch':False,'prompt_token_budget_violation':False,
            'error':None}
    # The prompt template is already assembled by the caller and attached to context.
    messages=context['messages']; record['prompt']=messages
    try:
        t0=time.perf_counter()
        response=client.chat.completions.create(model=model,messages=messages,temperature=temperature,
            max_tokens=max_tokens,response_format=schema)
        elapsed=time.perf_counter()-t0
        raw=response.choices[0].message.content if response.choices else None
        usage=getattr(response,'usage',None)
        prompt_usage=getattr(usage,'prompt_tokens',None) if usage else None
        completion_usage=getattr(usage,'completion_tokens',None) if usage else None
        finish=response.choices[0].finish_reason if response.choices else None
        parsed=validate_response(raw or '',variant,context['transmitted'])
        obj=parsed.get('parsed_json')
        label_parsed=bool(parsed.get('label_parse_valid'))
        valid=parsed.get('parse_status')=='valid'
        pred=obj.get('label') if isinstance(obj,dict) else None
        correct=bool(label_parsed and pred==claim.get('gold_label'))
        citation=bool(valid and correct_citation(obj,claim))
        mismatch=prompt_usage is not None and int(prompt_usage)!=int(context['prompt_tokens'])
        violation=prompt_usage is not None and int(prompt_usage)>int(budget)
        record.update({'generation_time_seconds':elapsed,'raw_response':raw,'parsed_json':obj,
            'parse_status':parsed['parse_status'],'label_parse_valid':label_parsed,'validation_errors':parsed.get('validation_errors',[]),
            'citation_valid':parsed.get('citation_valid'),'predicted_label':pred,
            'correct_label':correct and not violation,'correct_citation':citation and not violation,
            'api_usage_prompt_tokens':prompt_usage,'api_usage_completion_tokens':completion_usage,
            'prompt_token_mismatch':mismatch,'prompt_token_budget_violation':violation,
            'finish_reason':finish,'status':'completed' if label_parsed and not violation else 'invalid_response' if not violation else 'prompt_token_budget_violation'})
    except Exception as exc:
        record.update({'status':'api_error','parse_status':'api_error','error':repr(exc),
                       'generation_time_seconds':time.perf_counter()-started})
    return record
