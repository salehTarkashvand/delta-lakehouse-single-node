import json
import os

RESULTS_DIR = os.path.join(os.path.dirname(__file__), "..", "reports", "results")


def test_ingestion_result_exists():
    path = os.path.join(RESULTS_DIR, "01_ingestion.json")
    assert os.path.exists(path)
    with open(path) as f:
        data = json.load(f)
    assert data["rows"] == 200000


def test_merge_result_match():
    path = os.path.join(RESULTS_DIR, "02_merge_upsert.json")
    with open(path) as f:
        data = json.load(f)
    assert data["match"] is True
    assert data["final_row_count"] == data["expected_final_count"]


def test_time_travel_result():
    path = os.path.join(RESULTS_DIR, "03_time_travel_schema.json")
    with open(path) as f:
        data = json.load(f)
    assert "channel" in data["columns_after_evolution"]
    assert data["completed_before_accident"] > 0


def test_benchmark_result():
    path = os.path.join(RESULTS_DIR, "04_resource_benchmark.json")
    with open(path) as f:
        data = json.load(f)
    assert len(data["benchmarks"]) >= 7
    assert data["environment"]["ram_gb"] == 8