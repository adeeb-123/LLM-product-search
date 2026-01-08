from fastapi import Request, HTTPException
from app.db.redis import redis_client

RATE_LIMIT = 10  # per minute

async def rate_limit(request: Request):
    ip = request.client.host
    key = f"rl:{ip}"

    count = redis_client.incr(key)
    if count == 1:
        redis_client.expire(key, 60)

    if count > RATE_LIMIT:
        raise HTTPException(
            status_code=429,
            detail="Too many requests"
        )
