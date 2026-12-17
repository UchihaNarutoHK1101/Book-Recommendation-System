def rating(value):
    """Zero means unrated on Goodreads."""
    if value in (None, "", 0, "0"):
        return None
    stars = int(value)
    if not 1 <= stars <= 5 or float(value) != stars:
        raise ValueError(value)
    return stars
