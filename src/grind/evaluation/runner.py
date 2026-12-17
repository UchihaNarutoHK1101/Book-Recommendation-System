from statistics import mean

from grind.data.demo import TEST
from grind.models.base import MODELS
from grind.evaluation.metrics import evaluate


def benchmark(ranker, k=5):
    rows = {m: [] for m in MODELS}
    for history, targets in TEST:
        liked = [f"b{i:02}" for i in history]
        relevant = [f"b{i:02}" for i in targets]
        for m, ranked in ranker.rank(liked, liked, MODELS, k).items():
            rows[m].append(evaluate(ranked, relevant, k))
    return dict(run_id="demo", dataset="Synthetic", n_users=len(TEST), k=k,
                metrics={m: {key: mean(row[key] for row in group) for key in group[0]}
                         for m, group in rows.items()})
