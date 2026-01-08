from app.embeddings.vector_store import get_collection

def get_similar_products(product_id: str, limit: int = 5):
    collection = get_collection()

    results = collection.search(
        data=None,
        anns_field="embedding",
        expr=f"product_id != '{product_id}'",
        limit=limit + 5
    )

    return [hit.id for hit in results[0]]
