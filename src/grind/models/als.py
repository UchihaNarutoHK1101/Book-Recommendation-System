from implicit.als import AlternatingLeastSquares
from scipy.sparse import csr_matrix


def fit(matrix):
    model = AlternatingLeastSquares(factors=6, regularization=0.1, iterations=15,
                                    random_state=17, num_threads=1, use_gpu=False)
    model.fit(matrix, show_progress=False)
    return model


def score(model, liked):
    row = csr_matrix(([1.] * len(liked), ([0] * len(liked), liked)),
                     shape=(1, len(model.item_factors)), dtype="float32")
    return model.item_factors @ model.recalculate_user(0, row)
