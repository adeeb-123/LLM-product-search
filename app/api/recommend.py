from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.postgres import get_db
from app.models.product import Product
from app.schemas.recommendation import RecommendationResponse
from app.services.recommendation_engine import generate_recommendations

router = APIRouter(prefix="/recommend", tags=["Recommendations"])

@router.get("/{product_id}", response_model=RecommendationResponse)
def recommend(product_id: str, db: Session = Depends(get_db)):
    product = db.query(Product).get(product_id)

    if not product:
        return {"product_id": product_id, "recommendations": []}

    recs = generate_recommendations(product, db)

    return {
        "product_id": product.id,
        "recommendations": recs
    }
