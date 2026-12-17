from math import log2


def evaluate(ranked, relevant, k):
    relevant = set(relevant)
    if not relevant or k < 1:
        raise ValueError("Expected non-empty ground truth and positive k")
    hits = [i for i, book in enumerate(ranked[:k], 1) if book in relevant]
    dcg = sum(1 / log2(i + 1) for i in hits)
    ideal = sum(1 / log2(i + 2) for i in range(min(k, len(relevant))))
    return dict(precision=len(hits) / k, recall=len(hits) / len(relevant),
                ndcg=dcg / ideal, hit_rate=float(bool(hits)))
