# ЛР3. Улучшение поиска в RAG: BM25, RRF и cross-encoder

## 1. Вопрос, прогноз и правило выбора
Главный вопрос: какие ошибки Dense исправляют BM25, RRF и reranking и доходит ли улучшение поиска до ответа модели?
Прогноз до опытов: `forecast.md`; commit: ...
Правило выбора зафиксировано до экспериментов: MRR@3 → Recall@3 → простота BM25, RRF, RRF+CE.

## 2. Условия и индексы
SciFact hash/manifest: ...
Разбиение из ЛР2: dev 90 (Q+=60), holdout 210 (Q+=128); новое разбиение не создавалось.
Dense encoder + resolved revision: ...; BGE query instruction: ...; vectors SHA-256: ...
BM25: token pattern `[a-z0-9]+`, no stemming/stopwords, unique query terms, k1=1.2, b=0.75, Lucene IDF.
RRF: top-20 from Dense and BM25, c=60.
Cross-encoder: `cross-encoder/ms-marco-MiniLM-L6-v2`, revision ..., device ..., 512 tokens, truncation only on document side.
LLM/model/revision/endpoint/format: ...; generation settings, JSON Schema and context budget unchanged from LR2.

## 3. Эксперимент 1 — дополнительность поиска на dev (Q+=60)
| Variant | Hit@3 | Recall@3 | MRR@3 | Recall@20 |
|---|---:|---:|---:|---:|
| Dense | | | | |
| BM25 | | | | |
| RRF | | | | |

Таблица дополнительности на глубине 3 и 20: `complementarity.csv`.
Какие запросы BM25 нашёл, а Dense пропустил? Какие — наоборот? Сохраняет ли RRF эти находки в top-3?

## 4. Эксперимент 2 — cross-encoder и ответы модели
Поиск: сравнить RRF и RRF+CE по Hit@3, Recall@3, MRR@3, Recall@20. Проверить инвариант Recall@20.
Генерация на 90 dev claims: RRF 90 вызовов, RRF+CE 90; Dense k=3 взят из ЛР2 только при строгом совпадении prompt/context/model/config, иначе перезапущен.
| Variant | Accuracy | Recall SUPPORT | Recall CONTRADICT | Recall NOINFO | Correct citation / 60 | Rationale transmitted / 60 |
|---|---:|---:|---:|---:|---:|---:|
| Dense | | | | | | |
| RRF | | | | | | |
| RRF+CE | | | | | | |

Попарные переходы Dense→RRF, Dense→RRF+CE, RRF→RRF+CE: исправлено ..., испорчено ..., оба верны ..., оба неверны ...

Поиск, медиана и диапазон по 90 запросам: query encode, Dense search, Dense total, BM25, RRF, CE rerank: ...

## 5. Эксперимент 3 — выбор и holdout
Выбранный на dev вариант: ...; selection.json SHA-256: ...; commit: ...
| Variant | Dev MRR@3 | Holdout MRR@3 | Dev Recall@20 | Holdout Recall@20 | Dev Accuracy | Holdout Accuracy |
|---|---:|---:|---:|---:|---:|---:|
| Dense | | | | | | |
| Selected | | | | | | |

Holdout class distribution и recall: ...
Правильные ссылки / rationale transmitted: ...
Сколько уменьшилось преимущество: ... Почему это ожидаемо: ...

## 6. Четыре трейса
См. `trace_cases.md`: BM25-only hit, Dense-only hit, RRF changed top-3, CE changed answer. Для каждого — ранги/оценки, RRF вклады, порядок CE, реально переданные предложения, сырой ответ и этап появления/потери rationale.

## 7. Вывод
Ответить на главный вопрос с фактическими значениями. Выбрать итоговую рекомендацию с учётом dev и holdout, не перенастраивая выбор после holdout. Отдельно отметить, что рост MRR@3 не гарантирует роста Accuracy.

## 8. Кодогенерация и проверки
Какие части подготовлены ChatGPT: ...
Проверки: вручную сверенный BM25 на 3 документах, повтор слова и no-match; RRF toy example; CE candidate-set invariance; Dense top-5 совпадает с LR2; unit tests.
