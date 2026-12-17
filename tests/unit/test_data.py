import gzip
import duckdb
from grind.data.clean import rating
from grind.data.ingest import convert
from grind.data.split import partition
from grind.evaluation.exposure import coverage
from grind.evaluation.statistics import paired_interval


def test_convert(tmp_path):
    source = tmp_path / "example.json.gz"
    target = tmp_path / "example.parquet"
    source.write_bytes(gzip.compress(b'{"rating":4}\n{"rating":5}\n'))
    convert(source, target)
    assert duckdb.read_parquet(str(target)).fetchall() == [(4,), (5,)]


def test_helpers():
    assert rating("0") is None
    assert rating("4") == 4
    assert partition(10, 8, 10) == "test"
    assert partition(8, 8, 10) == "validation"
    assert coverage([[1, 2], [2]], [1, 2, 3, 4]) == .5
    assert list(paired_interval([1, 2], [0, 1], repeats=10)) == [1, 1]
