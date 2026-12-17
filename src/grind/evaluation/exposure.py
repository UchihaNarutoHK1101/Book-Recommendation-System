def coverage(rankings, catalog):
    books = set(catalog)
    if not books:
        raise ValueError("Empty catalog")
    shown = {item for row in rankings for item in row}
    return len(books & shown) / len(books)
