from fastapi import APIRouter, HTTPException
from api.loader import load
from api.schemas import Query
from grind.data.demo import BOOKS

router = APIRouter()


@router.post("/recommendations")
def recommend(body: Query):
    if not set(body.liked_ids) <= set(body.read_ids) <= BOOKS.keys():
        raise HTTPException(422, "Expected liked ⊆ read ⊆ catalog")
    results = load().rank(body.liked_ids, body.read_ids, body.models, body.k)
    rankings = {m: dict(status="ok", book_ids=results[m]) if m in results else
                dict(status="unavailable", book_ids=[], reason="Select a favorite")
                for m in body.models}
    return dict(run_id="demo", rankings=rankings,
                books={i: BOOKS[i] for row in results.values() for i in row})
