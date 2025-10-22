from fastapi import HTTPException, status

from app.redis.redis import refresh_lock as redis_refresh_lock

async def refresh_lock(chat_id, user_id, ttl: int = 300):
    refreshed_lock = await redis_refresh_lock(chat_id, user_id, ttl)
    if not refreshed_lock:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Adquiere el control del chat para hacer esta acción")
    else:
        return True
