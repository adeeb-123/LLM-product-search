from sqlalchemy.orm import Session
from app.models.product import Product

def build_product_context(db: Session, product_ids: list[str]) -> str:
    products = (
        db.query(Product)
        .filter(Product.id.in_(product_ids))
        .all()
    )

    context = ""
    for p in products:
        context += f"""
Product Name: {p.title}
Category: {p.category}
Brand: {p.brand}
Price: {p.price} {p.currency}
Description: {p.description}
Rating: {p.rating}

"""
    return context.strip()
