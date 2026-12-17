from pathlib import Path
from grind.data.ingest import convert

if __name__ == "__main__":
    for kind in ("books", "interactions"):
        source = Path(f"data/raw/goodreads_{kind}_fantasy_paranormal.json.gz")
        if not source.is_file():
            raise SystemExit(f"Missing input: {source}")
        convert(source, Path(f"data/processed/{kind}.parquet"))
