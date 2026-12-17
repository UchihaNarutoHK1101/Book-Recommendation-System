from fastapi import APIRouter, Query
from grind.data.demo import BOOKS

router = APIRouter()


@router.get("/books")
def books(q: str = "", limit: int = Query(20, ge=1, le=50)):
    return [dict(book_id=i, **b) for i, b in BOOKS.items()
            if q.casefold() in (b["title"] + " " + " ".join(b["authors"])).casefold()][:limit]
