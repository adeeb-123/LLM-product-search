from app.services.cache import cache_key
from app.db.redis import redis_client

def get_cached_search(query: str):
    return redis_client.get(cache_key("search", query))

def set_cached_search(query: str, results):
    redis_client.setex(
        cache_key("search", query),
        300,
        str(results)
    )
