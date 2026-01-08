from sqlalchemy.orm import Session
from app.models.product import Product

def fetch_products_by_ids(db: Session, ids: list[str]):
    return (
        db.query(Product)
        .filter(Product.id.in_(ids))
        .all()
    )
