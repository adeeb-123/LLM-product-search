import hashlib
from app.db.redis import redis_client

def cache_key(prefix: str, value: str):
    h = hashlib.sha256(value.encode()).hexdigest()
    return f"{prefix}:{h}"

def get_cached_embedding(text: str):
    key = cache_key("embed", text)
    cached = redis_client.get(key)
    return eval(cached) if cached else None

def set_cached_embedding(text: str, embedding: list):
    key = cache_key("embed", text)
    redis_client.setex(key, 86400, str(embedding))
