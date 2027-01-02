import os
import logging
import redis.asyncio as redis
from fastapi import Request, status
from fastapi.responses import JSONResponse
from app.config.settings import settings

logger = logging.getLogger(__name__)
redis_client = redis.Redis(host=settings.REDIS_HOST, port=6379, db=0)

RATE_LIMIT=10 # requests allowed
TIME_WINDOW=60# per this many secs

async def rate_limitter(request:Request, call_next):
    # skipping limit during test
    if os.getenv("TESTING")=="TRUE":
        return await call_next(request)
    # one counter per IP addr
    ip=request.client.host if request.client else "unknown"
    key=f"rate_limit : {ip}"

    try:
        async with redis_client.pipeline(transaction=True) as pipe:
            pipe.incr(key) # add 1 to the couter
            pipe.expire(key, TIME_WINDOW, nx=True) # start the timer once
            current , _= await pipe.execute()

    except redis.RedisError:
        logger.exception("Redis unavailable, skipping rate limit!")
        return await call_next(request)


    # over the limit : stop
    if current > RATE_LIMIT:
        return JSONResponse(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            content={"detail": "Too many requests!"},
            headers={"Retry-After": str(TIME_WINDOW)},
        )

    # under the limit: continue to the route
    return await call_next(request)


# run : docker run -d -p 6379:6379 --name notes-redis redis