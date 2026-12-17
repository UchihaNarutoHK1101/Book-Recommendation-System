def partition(timestamp, validation_start, test_start):
    """Use an audited UTC event timestamp, never silently impute a date."""
    if validation_start >= test_start:
        raise ValueError("Expected validation before test")
    if timestamp is None:
        return "unknown"
    if timestamp < validation_start:
        return "train"
    return "validation" if timestamp < test_start else "test"
