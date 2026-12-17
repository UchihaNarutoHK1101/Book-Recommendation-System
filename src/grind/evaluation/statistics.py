import numpy as np


def paired_interval(a, b, repeats=2000, seed=17):
    """95% bootstrap interval for the mean paired user-level difference."""
    a, b = np.asarray(a), np.asarray(b)
    if a.shape != b.shape or a.ndim != 1 or not len(a):
        raise ValueError("Expected aligned user vectors")
    diff = a - b
    rng = np.random.default_rng(seed)
    means = [rng.choice(diff, len(diff)).mean() for _ in range(repeats)]
    return np.quantile(means, [.025, .975])
