# ЛР3 — улучшение поиска в RAG: BM25, RRF и cross-encoder



## 0. Установка и импорт LR2

```bash
python -m pip install -r requirements.txt
```

Импортируй артефакты из корня своего проекта ЛР2 (путь поправь под свою структуру):

```bash
python import_lr2_artifacts.py --lr2-root ../lr2_scifact_rag
```

Импортер ожидает следующие файлы в LR2:

- `data/corpus.jsonl`, `data/claims_dev.jsonl`, `data/claims_dev_labeled.jsonl`, `data/splits.json`, `data/manifest.json`;
- `index/vectors.npy`, `index/doc_map.jsonl`, `index/documents.jsonl`, `index/rankings.jsonl`, `index/passport.json`, `index/manifest.json`;
- `configs/lr2.yaml`, `endpoint.yaml`, `response_schema.json`, `prompts/system.txt`, `prompts/rag_user.txt`;
- `runs/*/metadata.json` и `runs/*/results.jsonl` (если есть завершённый LR2 exp1 для reuse Dense answers).

Импорт проверяет размеры корпуса/индекса, split, checksum файлов и паспорт BGE. Для повторного использования Dense-ответов он различает незакоммиченные производные файлы в `data/`, `index/`, `runs/` и изменения исходного кода/конфигурации; изменения исходного кода блокируют reuse. При отсутствующих артефактах не подменяет их новыми значениями. `claims_dev.jsonl` и `claims_dev_labeled.jsonl` должны присутствовать в локальном проекте ЛР2; `claims_train.jsonl` для ЛР3 не требуется.

Импорт копирует точные промпты, schema, endpoint, настройки модели и retrieval в `prompts/`, `response_schema.json`, `endpoint.yaml`, `configs/lr3.yaml`. Проверь их перед Git commit. В `endpoint.yaml` заполни `model_revision`, `weights_format`, `server` и `hardware`, сохранив тот же LLM-профиль, что в LR2.

## 1. Проверки перед экспериментами

```bash
pytest -q
python check_inputs.py
python check_bm25.py
# После запуска vLLM из ЛР1:
python check_endpoint.py
```

Проверки включают ручной BM25-кейс из трёх документов с повтором слова и пустым совпадением, RRF игрушечный пример, сохранение множества кандидатов после CE и Dense top-5 против LR2.

## 2. Прогноз, Git и правило выбора


```bash
git init               
git add .
git commit -m "Prepare LR3 retrieval experiments"
```

Официальные retrieval/generation команды требуют чистого Git working tree. Результаты экспериментов находятся в игнорируемых каталогах. Правило выбора неизменно:

1. максимальный MRR@3 среди BM25, RRF, RRF+CE;
2. при равенстве — максимальный Recall@3;
3. при полном равенстве — более простой метод: BM25 → RRF → RRF+CE.

Плотный поиск — baseline и не является кандидатом отбора.

## 3. Построение dev-выдач (эксперимент 1 + retrieval часть эксперимента 2)

Останови сервер vLLM перед этим шагом, чтобы освободить VRAM для cross-encoder на GPU. После импорта проверь наличие `data/lr2_import_manifest.json`; он фиксирует происхождение split и индекса:

```bash
python build_dev_rankings.py
python evaluate_dev_retrieval.py
```

Для всех 90 dev claims сохраняются четыре списка top-20 с rank и score. Retrieval-запуск также создаёт `runs/<run_id>/metadata.json`, `results.jsonl`, `metrics.json` и отдельную запись MLflow; JSONL дополняется после каждого claim. Для RRF хранятся rank и contribution каждого источника. Dense top-5 сравнивается с прежним LR2 ranking и при несовпадении построение прерывается. Для Q+ (60 SUPPORT/CONTRADICT) вычисляются Hit@3, Recall@3, MRR@3 и Recall@20. Дополнительность Dense/BM25 считается на @3 и @20, включая число случаев, в которых RRF сохранил находку в top-3.

RRF использует первые 20 кандидатов каждого источника, `1/(60+rank)`, отсутствующий кандидат не получает вклад. Все tie breaks — меньший numeric doc_id первым. BM25 использует lowercase `re.findall(r"[a-z0-9]+", text)`, без stemming/stopwords, unique query terms, k1=1.2, b=0.75, Lucene IDF. Оценки float64.

## 4. Эксперимент 2 — генерация RRF и RRF+CE (180 вызовов)

```bash
# vLLM из ЛР1 должен быть запущен; кросс-энкодер и LLM используют одну RTX 5070 Ti.
python run_dev_generation.py
```

- 90 RRF + 90 RRF+CE;
- Dense RAG k=3 берётся из ЛР2 только если метаданные/настройки/промпты/бюджет совпадают и сохранённые prompt/transmitted context проходят побайтную проверку;
- иначе запускается ещё 90 Dense запросов на dev — это требуемый fallback из ТЗ.

Все новые вызовы сохраняются по одному в `runs/<run_id>/results.jsonl`; ошибка API/JSON не удаляется. Учитывается Accuracy, class recall, правильная ссылка и полное rationale. Отдельно измеряются по 90 запросам: query encoding, Dense search, BM25, RRF, CE reranking. Время чтения ранее сохранённой выдачи не используется.

## 5. Выбор варианта на dev — до holdout

```bash
python select_variant.py
# selection.json теперь нужно зафиксировать отдельным коммитом ДО holdout
git add selection.json
git commit -m "Freeze LR3 dev retrieval selection"
```

Создаётся неизменяемый `selection.json`: выбранный метод, MRR@3/Recall@3 всех кандидатов, правило, commit, SHA-256 config, endpoint, prompts, schema и dev metric file. После создания selection не меняй конфигурацию, модель, корпус, индекс, параметры BM25/RRF/CE или prompt. Holdout runner проверяет hash и блокирует повторный свежий запуск.

## 6. Эксперимент 3 — однократная отложенная проверка

Только после commit `selection.json`. На этапе retrieval желательно остановить vLLM, чтобы освободить VRAM для cross-encoder; перед генерацией сервер нужно снова запустить.

```bash
# vLLM можно остановить: этот шаг использует GPU только для cross-encoder
python build_holdout_rankings.py
python evaluate_holdout_retrieval.py

# Теперь снова запусти vLLM из ЛР1 и выполни 420 вызовов
python run_holdout.py
```

Система рассчитывает четыре retrieval списка для 210 holdout claims, оценивает retrieval только на 128 Q+ claims, затем вызывает LLM ровно два раза на каждое утверждение: Dense и выбранный вариант (420 вызовов). Holdout результаты не используются для изменения выбора. При прерывании retrieval используй `python build_holdout_rankings.py --resume`; при прерывании генерации используй тот же run ID:

```bash
python run_holdout.py --resume <holdout_run_id>
```

Без `--resume` второй независимый holdout запуск запрещён. Если обнаружена ошибка кода после просмотра holdout, старые результаты сохраняются, а повтор помечается как повторный и не подменяет первый.

## 7. Отчёт и артефакты

```bash
python make_report.py
python package_artifacts.py
```

Перед построением отчёта дождись статуса `completed` у retrieval и generation run. Основные результаты в `reports/generated/`: `dev_retrieval_metrics.csv`, `complementarity.csv`, `dev_answer_summary.csv`, `search_timing.csv`, `holdout_retrieval_metrics.csv`, `holdout_generation_metrics.json`, `dev_holdout_comparison.csv`, `trace_cases.md`, `report.md`. Архив `lr3_artifacts.zip` включает исходные и holdout rankings, generation JSONL, selection.json, метаданные/метрики, MLflow и манифесты (без весов моделей и исходного полного SciFact архива).

## 8. Пересчёт RRF для вопроса к защите (без новых вызовов)

Чтобы проверить, как меняется порядок при константе RRF `c=1`, пересчитай сохранённые Dense/BM25 выдачи на dev:

```bash
python rrf_sensitivity.py --constant 1
# Для конкретного claim можно напечатать оба списка top-20:
python rrf_sensitivity.py --constant 1 --claim-id <claim_id>
```

Скрипт не вызывает encoder, cross-encoder или LLM, не перезаписывает официальный RRF и не меняет `selection.json`; это отдельный sensitivity artifact в `reports/generated/`.

## 9. Метрики и важные определения

- Поиск считается только на Q+: SUPPORT и CONTRADICT; NOINFO не имеет релевантных документов.
- Retrieval: Hit@3, Recall@3, MRR@3, Recall@20.
- CE не добавляет документов: он только переставляет 20 RRF кандидатов, поэтому Recall@20 до/после обязан совпасть.
- Context builder остаётся из LR2: top-3 документов, целые предложения, бюджет 2048 токенов включая chat template.
- `rationale_transmitted=true`, если хотя бы один gold rationale целиком содержится в переданных sentence IDs того же doc_id.
- Correct citation требует правильную метку, doc_id эталонного источника и все rationale sentence IDs.
- Generation accuracy на всех dev/holdout claims; class recall отдельно по SUPPORT/CONTRADICT/NOINFO.
- Search times: median/min/max по 90 dev claims; holdout времена отдельно по 210.

## Каталоги

```text
src/lr3/{data,bm25,rrf,dense,reranker,retrieval,metrics,context,llm,runner}.py
import_lr2_artifacts.py
build_dev_rankings.py
evaluate_dev_retrieval.py
run_dev_generation.py
select_variant.py
run_holdout.py
make_report.py
package_artifacts.py
rrf_sensitivity.py
configs/lr3.yaml
prompts/                 # копии из LR2
response_schema.json     # копия из LR2
selection_rule.json
```
