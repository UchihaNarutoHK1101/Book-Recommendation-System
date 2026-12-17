"""Save the demo ALS factors for inspection. API trains its own demo instance."""
from pathlib import Path
from grind.ranking import DemoRanker

if __name__ == "__main__":
    folder = Path("artifacts/demo")
    folder.mkdir(parents=True, exist_ok=True)
    model = DemoRanker()
    model.als.save(str(folder / "als.npz"))
    (folder / "book_ids.txt").write_text("\n".join(model.ids), encoding="utf-8")
