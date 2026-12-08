from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from src.lr3.utils import read_jsonl,write_json
from src.lr3.data import load_inputs,relevant_docs


def md_table(rows,columns=None):
    if not rows: return 'Нет данных.'
    cols=columns or list(rows[0])
    def fmt(x):
        if x is None: return ''
        if isinstance(x,float): return f'{x:.4f}'
        return str(x)
    return '\n'.join(['| '+' | '.join(cols)+' |','| '+' | '.join(['---']*len(cols))+' |']+
                     ['| '+' | '.join(fmt(r.get(k)) for k in cols)+' |' for r in rows])


def top_list(rows,variant):
    lines=[]
    for x in rows['lists'][variant][:20]:
        if variant=='rrf':
            lines.append(f"{x['rank']}. doc_id={x['doc_id']} RRF={x['score']:.8f} (Dense rank={x['dense_rank']}, +{x['dense_contribution']:.8f}; BM25 rank={x['bm25_rank']}, +{x['bm25_contribution']:.8f})")
        elif variant=='rrf_ce':
            lines.append(f"{x['rank']}. doc_id={x['doc_id']} CE={x['score']:.6f}; RRF={x['rrf_score']:.8f} (Dense rank={x['dense_rank']}; BM25 rank={x['bm25_rank']})")
        else:
            lines.append(f"{x['rank']}. doc_id={x['doc_id']} score={x['score']:.8f}")
    return '\n'.join(lines) if lines else '(пустая выдача)'


def context_text(row,variant):
    ctx=row['contexts'][variant]['transmitted']
    if not ctx: return '(в контекст не вошёл ни один документ)'
    out=[]
    for d in ctx:
        out.append(f"DOC {d['doc_id']} — {d.get('title','')}")
        for s in d.get('sentences',[]): out.append(f"[{s['sentence_id']}] {s['text']}")
    return '\n'.join(out)


def answer_text(results,claim_id,variant):
    row=results.get((str(claim_id),variant))
    if not row: return 'Ответ для этого варианта не запускался.'
    raw=row.get('raw_response')
    return (f"status={row.get('status')}, parse={row.get('parse_status')}, predicted={row.get('predicted_label')}, "
            f"correct_label={row.get('correct_label')}, correct_citation={row.get('correct_citation')}\n\n"+
            '```json\n'+(raw or row.get('error') or '(нет ответа)')+'\n```')


def gold_rationale_text(claim):
    out=[]
    for doc_id,items in (claim.get('evidence') or {}).items():
        for item in items:
            ids=item.get('rationale') or item.get('sentences') or []
            if ids: out.append(f"DOC {doc_id} / {item.get('label')}: sentence IDs {list(ids)}")
    return "\n".join(out) if out else "(NOINFO: эталонного rationale нет)"


def render_trace(title,claim,rank_row,gen_map,extra=''):
    cid=str(claim['id']); label=claim.get('gold_label')
    content=[f'## {title}', '',f'**Claim {cid} / gold={label}:** {claim["claim"]}','',extra,'',
             '### Полные исходные top-20 lists',
             '**Dense**\n'+top_list(rank_row,'dense'),
             '**BM25**\n'+top_list(rank_row,'bm25'),
             '**RRF с вкладами обоих методов**\n'+top_list(rank_row,'rrf'),
             '**RRF + cross-encoder**\n'+top_list(rank_row,'rrf_ce'),
             '### Эталонное обоснование (doc_id и sentence IDs из разметки)',
             gold_rationale_text(claim),
             '### Переданные предложения (top-3 после сборки бюджета 2048)',
             '**Dense**\n```text\n'+context_text(rank_row,'dense')+'\n```',
             '**BM25**\n```text\n'+context_text(rank_row,'bm25')+'\n```',
             '**RRF**\n```text\n'+context_text(rank_row,'rrf')+'\n```',
             '**RRF + CE**\n```text\n'+context_text(rank_row,'rrf_ce')+'\n```',
             '### Ответы модели',
             '**Dense**\n'+answer_text(gen_map,cid,'dense'),
             '**RRF**\n'+answer_text(gen_map,cid,'rrf'),
             '**RRF + CE**\n'+answer_text(gen_map,cid,'rrf_ce'),
             '### Этап потери/восстановления свидетельства',
             'Сопоставьте ранги исходных списков, вклад RRF, порядок cross-encoder, фактически переданные sentence IDs и валидацию ссылки в ответе. BM25-only generation не входит в план 180 вызовов ЛР3, поэтому отдельный ответ BM25 не придумывается.', '']
    return '\n'.join(content)


def create_traces():
    _,_,dev,_,_=load_inputs()
    rankings=read_jsonl('index/dev_rankings.jsonl'); byrank={str(r['claim_id']):r for r in rankings}
    generation_info=Path('dev_generation_run.json')
    gen_map={}
    if generation_info.exists():
        run=json.loads(generation_info.read_text(encoding='utf-8'))
        path=Path(run['results_path'])
        if path.exists():
            for r in read_jsonl(path): gen_map[(str(r['claim_id']),r['variant'])]=r
    cases={}
    for c in dev:
        if c.get('gold_label') not in ('SUPPORT','CONTRADICT'): continue
        cid=str(c['id']); r=byrank[cid]; relevant=relevant_docs(c)
        dense3=bool({x['doc_id'] for x in r['lists']['dense'][:3]}&relevant)
        bm253=bool({x['doc_id'] for x in r['lists']['bm25'][:3]}&relevant)
        rrf3=bool({x['doc_id'] for x in r['lists']['rrf'][:3]}&relevant)
        if 'bm25_found_dense_missed' not in cases and bm253 and not dense3: cases['bm25_found_dense_missed']=(c,r)
        if 'dense_found_bm25_missed' not in cases and dense3 and not bm253: cases['dense_found_bm25_missed']=(c,r)
        dt=[x['doc_id'] for x in r['lists']['dense'][:3]]; bt=[x['doc_id'] for x in r['lists']['bm25'][:3]]; rt=[x['doc_id'] for x in r['lists']['rrf'][:3]]
        if 'rrf_changed_top3' not in cases and (rt!=dt or rt!=bt): cases['rrf_changed_top3']=(c,r)
    bygen={(str(r['claim_id']),r['variant']):r for r in gen_map.values()}
    dev_byid={str(c['id']):c for c in dev}
    for cid in dev_byid:
        a=bygen.get((cid,'rrf')); b=bygen.get((cid,'rrf_ce'))
        if a and b and (a.get('predicted_label')!=b.get('predicted_label') or a.get('parsed_json')!=b.get('parsed_json')):
            cases['reranking_changed_answer']=(dev_byid[cid],byrank[cid]); break
    titles={'bm25_found_dense_missed':'BM25 нашёл rationale в top-3, Dense — нет',
            'dense_found_bm25_missed':'Dense нашёл rationale в top-3, BM25 — нет',
            'rrf_changed_top3':'RRF изменил top-3 относительно Dense и/или BM25',
            'reranking_changed_answer':'Переранжирование изменило ответ модели'}
    order=['bm25_found_dense_missed','dense_found_bm25_missed','rrf_changed_top3','reranking_changed_answer']
    sections=[]
    for key in order:
        if key in cases:
            c,r=cases[key]; sections.append(render_trace(titles[key],c,r,gen_map))
        else:
            sections.append(f'## {titles[key]}\n\nПодходящий случай на dev не обнаружен; пример не синтезируется.\n')
    path=Path('reports/generated/trace_cases.md'); path.write_text('\n\n'.join(sections),encoding='utf-8')
    write_json({k:{'claim_id':str(v[0]['id']),'gold_label':v[0].get('gold_label')} for k,v in cases.items()},'reports/generated/trace_case_ids.json')


def main():
    out=Path('reports/generated'); out.mkdir(parents=True,exist_ok=True)
    required=['index/dev_retrieval_metrics.csv','index/dev_complementarity.csv','index/dev_search_timing.csv','selection.json']
    missing=[x for x in required if not Path(x).exists()]
    if missing: raise SystemExit('Missing required dev artifacts: '+', '.join(missing))
    dev_retr=pd.read_csv('index/dev_retrieval_metrics.csv').to_dict('records')
    comp=pd.read_csv('index/dev_complementarity.csv').to_dict('records')
    times=pd.read_csv('index/dev_search_timing.csv').to_dict('records')
    gen_summary={}; paired={}; generation_run=None
    if Path('dev_generation_run.json').exists():
        generation_run=json.loads(Path('dev_generation_run.json').read_text(encoding='utf-8'))
        mp=Path(generation_run['metrics_path'])
        if mp.exists():
            gm=json.loads(mp.read_text(encoding='utf-8')); gen_summary=gm.get('metrics',{}); paired=gm.get('paired_transitions',{})
    answer_table=[{'variant':k,'n':v.get('n'),'accuracy':v.get('accuracy'),
                   'recall_SUPPORT':v.get('class_recall',{}).get('SUPPORT'),
                   'recall_CONTRADICT':v.get('class_recall',{}).get('CONTRADICT'),
                   'recall_NOINFO':v.get('class_recall',{}).get('NOINFO'),
                   'correct_citation_fraction_positive':v.get('correct_citation_fraction_positive'),
                   'rationale_transmitted_fraction_positive':v.get('rationale_transmitted_fraction_positive')}
                  for k,v in gen_summary.items()]
    # Holdout outputs are read only after selection has been frozen.
    selection=json.loads(Path('selection.json').read_text(encoding='utf-8'))
    hold_retr=[]; hold_gen={}; hold_comp=None
    if Path('index/holdout_retrieval_metrics.csv').exists():
        hold_retr=pd.read_csv('index/holdout_retrieval_metrics.csv').to_dict('records')
    if Path('holdout_generation_run.json').exists():
        marker=json.loads(Path('holdout_generation_run.json').read_text(encoding='utf-8'))
        if marker.get('status')=='completed':
            run_dir=Path('runs')/marker['run_id']
            if (run_dir/'metrics.json').exists(): hold_gen=json.loads((run_dir/'metrics.json').read_text(encoding='utf-8'))

    create_traces()
    # CSVs are durable standalone tables.
    pd.DataFrame(dev_retr).to_csv(out/'dev_retrieval_metrics.csv',index=False)
    pd.DataFrame(comp).to_csv(out/'complementarity.csv',index=False)
    pd.DataFrame(answer_table).to_csv(out/'dev_answer_summary.csv',index=False)
    pd.DataFrame(times).to_csv(out/'search_timing.csv',index=False)
    if hold_retr: pd.DataFrame(hold_retr).to_csv(out/'holdout_retrieval_metrics.csv',index=False)
    if hold_gen: write_json(hold_gen,out/'holdout_generation_metrics.json')

    # Compare Dense and selected retrieval/answer results side by side, without tuning on holdout.
    comparison=[]
    dev_metrics={x['variant']:x for x in dev_retr}
    hold_metrics={x['variant']:x for x in hold_retr}
    for variant in ('dense',selection['selected_variant']):
        d=dev_metrics.get(variant,{}); h=hold_metrics.get(variant,{})
        dv=gen_summary.get(variant,{}); hv=hold_gen.get('generation',{}).get(variant,{})
        comparison.append({'variant':variant,'dev_mrr@3':d.get('mrr@3'),'holdout_mrr@3':h.get('mrr@3'),
                           'dev_recall@20':d.get('recall@20'),'holdout_recall@20':h.get('recall@20'),
                           'dev_accuracy':dv.get('accuracy'),'holdout_accuracy':hv.get('accuracy'),
                           'dev_correct_citation':dv.get('correct_citation_fraction_positive'),
                           'holdout_correct_citation':hv.get('correct_citation_fraction_positive')})
    if comparison: pd.DataFrame(comparison).to_csv(out/'dev_holdout_comparison.csv',index=False)

    # Figures: retrieval ranking and dev/holdout answer accuracy.
    try:
        df=pd.DataFrame(dev_retr).set_index('variant')
        ax=df[['mrr@3','recall@20']].plot(kind='bar',ylim=(0,1),rot=0)
        ax.set_ylabel('Score'); ax.set_title('Dev retrieval metrics'); ax.figure.tight_layout()
        ax.figure.savefig(out/'dev_retrieval.png',dpi=160); plt.close(ax.figure)
        if comparison:
            adf=pd.DataFrame(comparison).set_index('variant')[['dev_accuracy','holdout_accuracy']]
            ax=adf.plot(kind='bar',ylim=(0,1),rot=0); ax.set_ylabel('Accuracy')
            ax.set_title('Dev vs holdout: Dense and selected variant'); ax.figure.tight_layout()
            ax.figure.savefig(out/'dev_holdout_accuracy.png',dpi=160); plt.close(ax.figure)
    except Exception as exc: write_json({'plot_error':repr(exc)},out/'plot_warning.json')

    report=['# ЛР3. Улучшение поиска в RAG: BM25, RRF и cross-encoder','',
            '## 1. Прогноз и зафиксированное правило выбора',
            'Прогноз до запуска: см. `reports/forecast.md`. Выбор выполнен только по dev: максимальный MRR@3, затем Recall@3, затем простота BM25 → RRF → RRF+CE.',
            f"Выбранный вариант: **{selection['selected_variant']}**. Commit: `{selection.get('git_commit')}`. Config SHA-256: `{selection['config_sha256']}`.",'',
            '## 2. Поиск на dev (Q+=60)','',md_table(dev_retr,['variant','n_q_plus','hit@3','recall@3','mrr@3','hit@20','recall@20','mrr@20']),'',
            '## 3. Дополнительность Dense и BM25','',md_table(comp,['depth','group','n_claims','rrf_preserved_relevant_in_top3','rrf_preservation_fraction']),'',
            '## 4. Ответы модели на dev','',md_table(answer_table,['variant','n','accuracy','recall_SUPPORT','recall_CONTRADICT','recall_NOINFO','correct_citation_fraction_positive','rationale_transmitted_fraction_positive']),'',
            'Попарные переходы (исправлено/испорчено):','```json',json.dumps(paired,ensure_ascii=False,indent=2),'```','',
            '## 5. Время поиска на dev','',md_table(times,['stage','n_queries','median_s','min_s','max_s']),'',
            '## 6. Отложенная проверка','',
            'Holdout открывался только после selection.json. Метрики показываются рядом с dev; вывод и рекомендация не используются для изменения выбора.','',
            md_table(comparison,['variant','dev_mrr@3','holdout_mrr@3','dev_recall@20','holdout_recall@20','dev_accuracy','holdout_accuracy','dev_correct_citation','holdout_correct_citation']),'',
            'Holdout retrieval:','```json',json.dumps(hold_metrics,ensure_ascii=False,indent=2),'```','',
            'Holdout generation (including class recall and citation/rationale metrics):','```json',json.dumps(hold_gen.get('generation',{}),ensure_ascii=False,indent=2),'```','',
            'Попарные переходы Dense → selected на holdout:','```json',json.dumps(hold_gen.get('paired_dense_to_selected',{}),ensure_ascii=False,indent=2),'```','',
            'Распределение классов holdout:','```json',json.dumps(hold_gen.get('holdout_class_distribution',{}),ensure_ascii=False,indent=2),'```','',
            '## 7. Разбор четырёх трейсов','', 'Подробные списки, RRF-вклады, фактически переданный контекст и ответы модели — в `trace_cases.md`. Если на dev не встретился подходящий случай, это явно отмечено без синтетического примера.','',
            '## 8. Выводы','', 'Заполнить выводы по фактическим результатам. Повышение MRR@3 не означает автоматического роста Accuracy; сравнить долю переданного rationale и правильных ссылок. Если преимущество уменьшилось на holdout, это ожидаемо из-за отбора по dev и отличающегося распределения классов.','',
            '## 9. Кодогенерация и проверки','', 'Реализация подготовлена с помощью ChatGPT. Проверены BM25 вручную на трёх документах, дублирующийся query term и no-match, RRF toy example, числовой tie-break, Recall@20-инвариант переранжирования и Dense top-5 против индекса ЛР2.']
    (out/'report.md').write_text('\n'.join(report)+'\n',encoding='utf-8')
    print(f'Report written to {out}')

if __name__=='__main__': main()
