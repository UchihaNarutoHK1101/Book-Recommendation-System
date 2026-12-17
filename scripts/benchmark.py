import json
from grind.evaluation.runner import benchmark
from grind.ranking import DemoRanker

if __name__ == "__main__":
    print(json.dumps(benchmark(DemoRanker()), indent=2))
