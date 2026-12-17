import json
from pathlib import Path
from fastapi.testclient import TestClient
from api.main import app

client = TestClient(app, base_url="http://testserver/api/v1/")
body = json.loads(Path("contracts/examples/request.json").read_text())


def test_rank():
    results = client.post("recommendations", json=body).json()
    assert set(results["rankings"]) == set(body["models"])
    for row in results["rankings"].values():
        ids = set(row["book_ids"])
        assert len(ids) == body["k"]
        assert ids.isdisjoint(body["read_ids"])
        assert ids <= results["books"].keys()


def test_cold_start():
    data = dict(body, liked_ids=[])
    ranks = client.post("recommendations", json=data).json()["rankings"]
    assert ranks["als"]["status"] == "unavailable"
    assert ranks["popularity"]["status"] == "ok"
    assert client.post("recommendations", json=dict(body, read_ids=[])).status_code == 422


def test_report():
    assert client.get("books?q=dune").json()[0]["title"] == "Dune"
    metrics = client.get("benchmarks/demo").json()["metrics"]
    assert set(metrics) == set(body["models"])
    assert all(0 <= v <= 1 for row in metrics.values() for v in row.values())
