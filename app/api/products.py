from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.postgres import get_db
from app.models.product import Product
from app.schemas.product import ProductCreate, ProductResponse
from app.embeddings.generator import generate_embedding
from app.embeddings.text_builder import build_embedding_text
from app.embeddings.vector_store import get_collection

router = APIRouter(prefix="/products", tags=["Products"])

@router.post("", response_model=ProductResponse)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    product = Product(**payload.dict())
    db.add(product)
    db.commit()
    db.refresh(product)

    # Generate embedding
    text = build_embedding_text(product)
    embedding = generate_embedding(text)

    # Store in vector DB
    collection = get_collection()
    collection.insert([
        [str(product.id)],
        [embedding]
    ])

    return product
