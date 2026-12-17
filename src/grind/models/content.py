import numpy as np
from sklearn.metrics.pairwise import cosine_similarity


def score(features, liked):
    profile = np.asarray(features[liked].mean(axis=0))
    return cosine_similarity(profile, features).ravel()
