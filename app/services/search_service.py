from app.embeddings.generator import generate_embedding
from app.embeddings.vector_store import get_collection

def semantic_vector_search(query: str, limit: int = 10):
    collection = get_collection()
    query_embedding = generate_embedding(query)

    results = collection.search(
        data=[query_embedding],
        anns_field="embedding",
        param={
            "metric_type": "COSINE",
            "params": {"nprobe": 10}
        },
        limit=limit * 2,  # fetch more for re-ranking
        output_fields=["product_id"]
    )

    return results[0]
