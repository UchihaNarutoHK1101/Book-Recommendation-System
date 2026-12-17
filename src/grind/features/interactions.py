from scipy.sparse import csr_matrix


def positive_matrix(histories, n_books):
    pairs = [(u, i - 1) for u, row in enumerate(histories) for i in set(row)]
    users, books = zip(*pairs)
    return csr_matrix(([1.0] * len(pairs), (users, books)),
                      shape=(len(histories), n_books), dtype="float32")
