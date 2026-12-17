from sklearn.feature_extraction.text import TfidfVectorizer


def vectorize(books):
    return TfidfVectorizer(ngram_range=(1, 2)).fit_transform(
        book["text"] for book in books.values()
    )
