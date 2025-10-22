import os
from redis.asyncio.client import Redis

redis: Redis | None = None


async def init_redis_pool(url: str = None) -> Redis:
    """
    Initializes the Redis connection pool. Should be called at startup.
    """
    global redis
    if redis is None:
        redis_url = url or os.environ.get("REDIS_URL", "redis://redis")
        redis = Redis.from_url(redis_url, decode_responses=True)
    return redis


async def get_redis() -> Redis:
    """
    FastAPI dependency to get the shared Redis connection.
    Initializes it if it doesn't exist.
    """
    return await init_redis_pool()


async def refresh_lock(chat_id: int, user_id: str, ttl: int = 300) -> bool:
    """
    Refreshes the TTL of a lock if the user is the owner.
    """
    redis_client = await get_redis()
    lock_key = f"lock:chat:{chat_id}"

    async with redis_client.pipeline(transaction=True) as pipe:
        try:
            await pipe.watch(lock_key)
            lock_owner = await pipe.get(lock_key)

            pipe.multi()
            if lock_owner == user_id:
                await pipe.expire(lock_key, ttl)
                results = await pipe.execute()
                return results[0] if results else False
        except Exception:
            # The key was changed by another process, or another error occurred
            return False
    return False
