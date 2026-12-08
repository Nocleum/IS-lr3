from __future__ import annotations
import json
from pathlib import Path
import pandas as pd
from src.lr3.utils import write_json,sha256_file,git_metadata,utc_now


def main():
    out=Path('selection.json')
    if out.exists(): raise SystemExit('selection.json already exists. It is frozen; do not overwrite after looking at holdout.')
    if Path('index/holdout_rankings.jsonl').exists() or Path('holdout_generation_run.json').exists() or Path('holdout_started.json').exists():
        raise SystemExit('Holdout has already been opened; selection cannot be changed.')
    metrics_path=Path('index/dev_retrieval_metrics.csv')
    if not metrics_path.exists(): raise SystemExit('Run evaluate_dev_retrieval.py first')
    generation_marker=Path('dev_generation_run.json')
    if not generation_marker.exists(): raise SystemExit('Run and complete run_dev_generation.py before freezing the dev selection.')
    generation_info=json.loads(generation_marker.read_text(encoding='utf-8'))
    generation_dir=Path(generation_info['results_path']).parent
    generation_meta=json.loads((generation_dir/'metadata.json').read_text(encoding='utf-8'))
    if generation_meta.get('status')!='completed': raise SystemExit('Dev generation must be completed before selection.')
    import yaml
    cfg=yaml.safe_load(Path('configs/lr3.yaml').read_text(encoding='utf-8'))
    frozen_rule=json.loads(Path('selection_rule.json').read_text(encoding='utf-8'))
    if cfg['selection']['candidates']!=frozen_rule['candidates'] or cfg['selection']['primary_metric']!=frozen_rule['primary_metric'] or cfg['selection']['tie_break_metrics']!=frozen_rule['tie_break_metrics'] or cfg['selection']['simplicity_order']!=frozen_rule['simplicity_order']:
        raise SystemExit('configs/lr3.yaml selection rule differs from the pre-registered selection_rule.json')
    if not Path('index/dev_rankings.jsonl').exists() or not Path('index/dev_retrieval_manifest.json').exists():
        raise SystemExit('Missing complete dev rankings/manifest.')
    df=pd.read_csv(metrics_path).set_index('variant')
    candidates=frozen_rule['candidates']
    missing=set(candidates)-set(df.index)
    if missing: raise SystemExit(f'Missing dev candidates {sorted(missing)}')
    simplicity={name:i for i,name in enumerate(cfg['selection']['simplicity_order'])}
    rows=[]
    for name in candidates:
        mrr=float(df.loc[name,'mrr@3']); recall=float(df.loc[name,'recall@3'])
        if not __import__('math').isfinite(mrr) or not __import__('math').isfinite(recall):
            raise SystemExit(f'Non-finite dev selection metric for {name}: MRR@3={mrr}, Recall@3={recall}')
        rows.append({'variant':name,'mrr@3':mrr,'recall@3':recall,'simplicity_rank':simplicity[name]})
    # Strict tuple order directly implements the pre-registered dev-only rule.
    ranked=sorted(rows,key=lambda x:(-x['mrr@3'],-x['recall@3'],x['simplicity_rank']))
    git=git_metadata(require_clean=True)
    if not git.get('commit'): raise SystemExit('Commit the project before freezing selection.json')
    config_hash=sha256_file('configs/lr3.yaml')
    record={'selected_variant':ranked[0]['variant'],'dev_ranking':ranked,'selection_rule':frozen_rule,
            'selection_rule_sha256':sha256_file('selection_rule.json'),
            'selection_rule_frozen_before_experiments':True,'selected_at':utc_now(),
            'git_commit':git['commit'],'git_worktree_dirty':git['dirty'],
            'config_sha256':config_hash,'endpoint_sha256':sha256_file('endpoint.yaml'),
            'schema_sha256':sha256_file('response_schema.json'),
            'prompt_hashes':{x:sha256_file(Path('prompts')/x) for x in ('system.txt','rag_user.txt')},
            'dev_metrics_sha256':sha256_file(metrics_path),
            'dev_rankings_sha256':sha256_file('index/dev_rankings.jsonl'),
            'dev_data_manifest_sha256':sha256_file('data/manifest.json'),
            'lr2_import_manifest_sha256':sha256_file('data/lr2_import_manifest.json'),
            'dense_passport_sha256':sha256_file('index/passport.json'),
            'dense_index_manifest_sha256':sha256_file('index/manifest.json'),
            'dev_retrieval_manifest_sha256':sha256_file('index/dev_retrieval_manifest.json'),
            'dev_generation_results_sha256':sha256_file(generation_info['results_path']),
            'dev_generation_metrics_sha256':sha256_file(generation_info['metrics_path']),
            'model':cfg['llm']['model'],
            'holdout_policy':'No holdout-derived change to selection or parameters.'}
    write_json(record,out)
    print(json.dumps(record,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
