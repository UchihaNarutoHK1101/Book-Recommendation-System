import numpy as np

from grind.data.demo import BOOKS, TRAIN
from grind.features.interactions import positive_matrix
from grind.features.text import vectorize
from grind.models import als, content, hybrid
from grind.models.popularity import weighted_rating


class DemoRanker:
    def __init__(self):
        self.ids = list(BOOKS)
        self.features = vectorize(BOOKS)
        matrix = positive_matrix(TRAIN, len(self.ids))
        self.als = als.fit(matrix)
        # Assign synthetic four/five-star ratings to the positive events.
        counts = np.asarray(matrix.sum(axis=0)).ravel()
        ratings = matrix.copy()
        ratings.data = np.random.default_rng(17).integers(4, 6, matrix.nnz)
        self.pop = weighted_rating(counts, np.asarray(ratings.sum(axis=0)).ravel())

    def rank(self, liked, read, models, k):
        excluded = set(read) | set(liked)
        pool = [i for i, book in enumerate(self.ids) if book not in excluded]
        if not pool:
            return {m: [] for m in models}
        scores = {"popularity": self.pop[pool]}
        if liked:
            indices = sorted({self.ids.index(book) for book in liked})
            scores["content"] = content.score(self.features, indices)[pool]
            scores["als"] = als.score(self.als, indices)[pool]
            scores["hybrid"] = hybrid.combine(scores["content"], scores["als"])
        return {m: [self.ids[pool[i]] for i in np.argsort(-scores[m], kind="stable")[:k]]
                for m in models if m in scores}
