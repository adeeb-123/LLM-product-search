from sqlalchemy.orm import Session
from app.models.product import Product

def get_popular_products(db: Session, category: str, limit: int = 5):
    return (
        db.query(Product)
        .filter(Product.category == category)
        .order_by(Product.rating.desc())
        .limit(limit)
        .all()
    )
