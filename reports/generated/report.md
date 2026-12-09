# ЛР3. Улучшение поиска в RAG: BM25, RRF и cross-encoder

## 1. Прогноз и зафиксированное правило выбора
Прогноз до запуска: см. `reports/forecast.md`. Выбор выполнен только по dev: максимальный MRR@3, затем Recall@3, затем простота BM25 → RRF → RRF+CE.
Выбранный вариант: **rrf_ce**. Commit: `efdc002eb92e62e38ff82a31aca306ee50b79350`. Config SHA-256: `17d3bf9a13cba6454fa5e8432b0091341d3a1abd331d9da9ea0d1dcbe770ebd4`.

## 2. Поиск на dev (Q+=60)

| variant | n_q_plus | hit@3 | recall@3 | mrr@3 | hit@20 | recall@20 | mrr@20 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dense |  | 0.8500 | 0.8144 | 0.7528 | 0.9667 | 0.9517 | 0.7711 |
| bm25 |  | 0.7833 | 0.7653 | 0.7000 | 0.9667 | 0.9450 | 0.7261 |
| rrf |  | 0.8667 | 0.8269 | 0.7472 | 0.9667 | 0.9567 | 0.7668 |
| rrf_ce |  | 0.8667 | 0.8444 | 0.7972 | 0.9667 | 0.9567 | 0.8138 |

## 3. Дополнительность Dense и BM25

| depth | group | n_claims | rrf_preserved_relevant_in_top3 | rrf_preservation_fraction |
| --- | --- | --- | --- | --- |
| 3 | both | 44 | 44 | 1.0000 |
| 3 | dense_only | 7 | 4 | 0.5714 |
| 3 | bm25_only | 3 | 3 | 1.0000 |
| 3 | neither | 6 | 1 | 0.1667 |
| 20 | both | 57 | 52 | 0.9123 |
| 20 | dense_only | 1 | 0 | 0.0000 |
| 20 | bm25_only | 1 | 0 | 0.0000 |
| 20 | neither | 1 | 0 | 0.0000 |

## 4. Ответы модели на dev

| variant | n | accuracy | recall_SUPPORT | recall_CONTRADICT | recall_NOINFO | correct_citation_fraction_positive | rationale_transmitted_fraction_positive |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dense | 90 | 0.7222 | 0.7333 | 0.7667 | 0.6667 | 0.5667 | 0.8500 |
| rrf | 90 | 0.7556 | 0.8000 | 0.7667 | 0.7000 | 0.5667 | 0.8667 |
| rrf_ce | 90 | 0.7778 | 0.8333 | 0.8333 | 0.6667 | 0.5833 | 0.8667 |

Попарные переходы (исправлено/испорчено):
```json
{
  "dense_to_rrf": {
    "paired_n": 90,
    "fixed": 8,
    "broken": 5,
    "both_correct": 60,
    "both_wrong": 17
  },
  "dense_to_rrf_ce": {
    "paired_n": 90,
    "fixed": 6,
    "broken": 1,
    "both_correct": 64,
    "both_wrong": 19
  },
  "rrf_to_rrf_ce": {
    "paired_n": 90,
    "fixed": 6,
    "broken": 4,
    "both_correct": 64,
    "both_wrong": 16
  }
}
```

## 5. Время поиска на dev

| stage | n_queries | median_s | min_s | max_s |
| --- | --- | --- | --- | --- |
| query_encode_s | 90 | 0.0099 | 0.0080 | 0.0139 |
| dense_search_s | 90 | 0.0045 | 0.0021 | 0.0068 |
| dense_total_s | 90 | 0.0149 | 0.0116 | 0.0207 |
| bm25_s | 90 | 0.0233 | 0.0014 | 0.0487 |
| rrf_s | 90 | 0.0000 | 0.0000 | 0.0001 |
| rerank_s | 90 | 0.0392 | 0.0294 | 0.0964 |

## 6. Отложенная проверка

Holdout открывался только после selection.json. Метрики показываются рядом с dev; вывод и рекомендация не используются для изменения выбора.

| variant | dev_mrr@3 | holdout_mrr@3 | dev_recall@20 | holdout_recall@20 | dev_accuracy | holdout_accuracy | dev_correct_citation | holdout_correct_citation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dense | 0.7528 | 0.8607 | 0.9517 | 0.9844 | 0.7222 | 0.6429 | 0.5667 | 0.5547 |
| rrf_ce | 0.7972 | 0.8685 | 0.9567 | 0.9961 | 0.7778 | 0.6381 | 0.5833 | 0.6016 |

Holdout retrieval:
```json
{
  "dense": {
    "variant": "dense",
    "hit@3": 0.8984375,
    "recall@3": 0.890625,
    "mrr@3": 0.8606770833333334,
    "hit@20": 0.984375,
    "recall@20": 0.984375,
    "mrr@20": 0.8737289186507936,
    "n_q_plus": 128
  },
  "bm25": {
    "variant": "bm25",
    "hit@3": 0.8671875,
    "recall@3": 0.8509114583333333,
    "mrr@3": 0.7994791666666667,
    "hit@20": 0.9609375,
    "recall@20": 0.94921875,
    "mrr@20": 0.8146301181457432,
    "n_q_plus": 128
  },
  "rrf": {
    "variant": "rrf",
    "hit@3": 0.890625,
    "recall@3": 0.87890625,
    "mrr@3": 0.8372395833333334,
    "hit@20": 1.0,
    "recall@20": 0.99609375,
    "mrr@20": 0.8534841705945735,
    "n_q_plus": 128
  },
  "rrf_ce": {
    "variant": "rrf_ce",
    "hit@3": 0.953125,
    "recall@3": 0.9303385416666666,
    "mrr@3": 0.8684895833333333,
    "hit@20": 1.0,
    "recall@20": 0.99609375,
    "mrr@20": 0.8758342352092352,
    "n_q_plus": 128
  }
}
```

Holdout generation (including class recall and citation/rationale metrics):
```json
{
  "dense": {
    "n": 210,
    "accuracy": 0.6428571428571429,
    "class_recall": {
      "SUPPORT": 0.7659574468085106,
      "CONTRADICT": 0.7058823529411765,
      "NOINFO": 0.47560975609756095
    },
    "correct_citation_fraction_positive": 0.5546875,
    "rationale_transmitted_fraction_positive": 0.8984375,
    "parse_errors": 0,
    "citation_validation_errors": 1,
    "prompt_token_budget_violations": 0,
    "api_errors": 0
  },
  "rrf_ce": {
    "n": 210,
    "accuracy": 0.638095238095238,
    "class_recall": {
      "SUPPORT": 0.8191489361702128,
      "CONTRADICT": 0.6470588235294118,
      "NOINFO": 0.4268292682926829
    },
    "correct_citation_fraction_positive": 0.6015625,
    "rationale_transmitted_fraction_positive": 0.953125,
    "parse_errors": 0,
    "citation_validation_errors": 0,
    "prompt_token_budget_violations": 0,
    "api_errors": 0
  }
}
```

Попарные переходы Dense → selected на holdout:
```json
{
  "paired_n": 210,
  "fixed": 10,
  "broken": 11,
  "both_correct": 124,
  "both_wrong": 65
}
```

Распределение классов holdout:
```json
{
  "SUPPORT": 94,
  "CONTRADICT": 34,
  "NOINFO": 82
}
```

## 7. Разбор четырёх трейсов

Подробные списки, RRF-вклады, фактически переданный контекст и ответы модели — в `trace_cases.md`. Если на dev не встретился подходящий случай, это явно отмечено без синтетического примера.

## 8. Выводы

Заполнить выводы по фактическим результатам. Повышение MRR@3 не означает автоматического роста Accuracy; сравнить долю переданного rationale и правильных ссылок. Если преимущество уменьшилось на holdout, это ожидаемо из-за отбора по dev и отличающегося распределения классов.

## 9. Кодогенерация и проверки

Реализация подготовлена с помощью ChatGPT. Проверены BM25 вручную на трёх документах, дублирующийся query term и no-match, RRF toy example, числовой tie-break, Recall@20-инвариант переранжирования и Dense top-5 против индекса ЛР2.
