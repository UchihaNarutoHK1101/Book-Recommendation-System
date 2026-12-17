from functools import lru_cache
from fastapi import APIRouter
from api.loader import load
from grind.evaluation.runner import benchmark

router = APIRouter()


@router.get("/benchmarks")
def runs():
    return ["demo"]


@router.get("/benchmarks/demo")
@lru_cache
def demo():
    return benchmark(load())
