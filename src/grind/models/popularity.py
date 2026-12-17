def weighted_rating(counts, sums, prior=10):
    global_mean = sums.sum() / counts.sum()
    return (sums + prior * global_mean) / (counts + prior)
