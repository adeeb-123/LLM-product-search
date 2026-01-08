from sqlalchemy.orm import Session
from app.models.product import Product
from app.services.complementary_rules import get_complementary_categories

def get_complementary_products(db: Session, category: str, limit: int = 5):
    categories = get_complementary_categories(category)

    if not categories:
        return []

    return (
        db.query(Product)
        .filter(Product.category.in_(categories))
        .limit(limit)
        .all()
    )
