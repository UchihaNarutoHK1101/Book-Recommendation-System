from functools import lru_cache
from grind.ranking import DemoRanker


@lru_cache
def load():
    return DemoRanker()
