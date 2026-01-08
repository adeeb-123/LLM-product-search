from pydantic import BaseModel
from typing import List
from uuid import UUID

class SearchRequest(BaseModel):
    query: str
    limit: int = 10

class SearchResult(BaseModel):
    id: UUID
    title: str
    category: str
    brand: str
    price: float
    rating: float
    score: float

class SearchResponse(BaseModel):
    results: List[SearchResult]
