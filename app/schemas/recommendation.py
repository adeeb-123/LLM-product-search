from pydantic import BaseModel
from typing import List
from uuid import UUID

class RecommendationResponse(BaseModel):
    product_id: UUID
    recommendations: List[UUID]
