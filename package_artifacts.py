from __future__ import annotations
from pathlib import Path
import zipfile

INCLUDE = [
    Path("data/manifest.json"), Path("data/splits.json"), Path("data/lr2_import_manifest.json"),
    Path("data/lr2_source_runs"),
    Path("index/passport.json"), Path("index/manifest.json"),
    Path("selection_rule.json"), Path("selection.json"),
    Path("index/dev_rankings.jsonl"), Path("index/holdout_rankings.jsonl"),
    Path("index/dev_retrieval_manifest.json"), Path("index/holdout_retrieval_manifest.json"),
    Path("index/dense_top5_check.json"), Path("index/dev_retrieval_run.json"),
    Path("index/holdout_retrieval_run.json"), Path("index/dev_search_timings.json"),
    Path("index/holdout_search_timings.json"), Path("index/dev_evaluation.json"),
    Path("index/dev_retrieval_metrics.csv"), Path("index/dev_retrieval_per_claim.csv"),
    Path("index/dev_complementarity.csv"), Path("index/dev_search_timing.csv"),
    Path("index/holdout_retrieval_metrics.csv"), Path("index/holdout_retrieval_metrics.json"),
    Path("runs"), Path("reports/forecast.md"), Path("reports/report_template.md"),
    Path("reports/generated"), Path("mlflow.db"), Path("mlartifacts"), Path("mlruns"),
    Path("dev_generation_run.json"), Path("holdout_generation_run.json"),
    Path("holdout_started.json"),
]
EXCLUDE_PARTS = {"__pycache__", ".pytest_cache", ".git"}

def main():
    output = Path("lr3_artifacts.zip")
    included = []
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for item in INCLUDE:
            if not item.exists():
                continue
            files = [item] if item.is_file() else sorted(p for p in item.rglob("*") if p.is_file())
            for path in files:
                if any(part in EXCLUDE_PARTS for part in path.parts):
                    continue
                if path.suffix in {".safetensors", ".bin", ".pt", ".pth", ".ckpt"}:
                    continue
                z.write(path, arcname=str(path))
                included.append(str(path))
    with zipfile.ZipFile(output) as z:
        bad = z.testzip()
    if bad:
        raise RuntimeError(f"ZIP integrity failure in {bad}")
    print(f"Created {output}: {output.stat().st_size:,} bytes, {len(included)} files; ZIP test passed")
    for name in included:
        print(" -", name)

if __name__ == "__main__":
    main()
