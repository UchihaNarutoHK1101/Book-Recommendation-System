from pathlib import Path
import duckdb


def convert(source: Path, target: Path):
    """Stream newline-delimited JSON into compressed Parquet."""
    if target.exists():
        raise FileExistsError(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    with duckdb.connect() as db:
        rows = db.read_json(str(source), format="newline_delimited",
                            maximum_object_size=67108864)
        rows.write_parquet(str(target), compression="zstd")
