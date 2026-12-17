import pytest
from grind.evaluation.metrics import evaluate


def test_order():
    a = evaluate("abcxy", "abcde", 5)
    b = evaluate("xyabc", "abcde", 5)
    assert a["ndcg"] == pytest.approx(.7227, abs=.0001)
    assert b["ndcg"] < a["ndcg"]
    assert a["precision"] == b["recall"] == .6
