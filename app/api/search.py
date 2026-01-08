from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.postgres import get_db
from app.schemas.search import SearchRequest, SearchResponse, SearchResult
from app.services.search_service import semantic_vector_search
from app.services.product_fetcher import fetch_products_by_ids
from app.services.ranker import rank_products

router = APIRouter(prefix="/search", tags=["Search"])

@router.post("", response_model=SearchResponse)
def search_products(payload: SearchRequest, db: Session = Depends(get_db)):
    vector_hits = semantic_vector_search(payload.query, payload.limit)

    product_ids = [hit.id for hit in vector_hits]
    products = fetch_products_by_ids(db, product_ids)

    ranked = rank_products(vector_hits, products)

    results = [
        SearchResult(
            id=p.id,
            title=p.title,
            category=p.category,
            brand=p.brand,
            price=float(p.price),
            rating=p.rating,
            score=round(score, 4)
        )
        for p, score in ranked[:payload.limit]
    ]

    return SearchResponse(results=results)
