from sentence_transformers import SentenceTransformer
from app.services.cache import get_cached_embedding, set_cached_embedding

model = SentenceTransformer("all-MiniLM-L6-v2")

def generate_embedding(text: str) -> list[float]:
    cached = get_cached_embedding(text)
    if cached:
        return cached

    embedding = model.encode(text).tolist()
    set_cached_embedding(text, embedding)
    return embedding
