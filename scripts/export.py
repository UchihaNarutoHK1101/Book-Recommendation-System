import json
from pathlib import Path
from grind.evaluation.runner import benchmark
from grind.ranking import DemoRanker

if __name__ == "__main__":
    folder = Path("reports/demo")
    folder.mkdir(parents=True, exist_ok=True)
    summary = benchmark(DemoRanker())
    (folder / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
