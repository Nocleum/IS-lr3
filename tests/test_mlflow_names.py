from src.lr3.utils import mlflow_metric_name

def test_at_is_normalized():
    assert mlflow_metric_name("dense.hit@3") == "dense.hit_at_3"
    assert mlflow_metric_name("rrf.mrr@20") == "rrf.mrr_at_20"

def test_allowed_names_are_preserved():
    assert mlflow_metric_name("dense.accuracy") == "dense.accuracy"
