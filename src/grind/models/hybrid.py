import numpy as np


def normalize(values):
    span = np.ptp(values)
    return (values - values.min()) / span if span else np.zeros_like(values)


def combine(content, als, alpha=0.5):
    return (1 - alpha) * normalize(content) + alpha * normalize(als)
