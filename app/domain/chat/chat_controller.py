import logging

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse

from app.domain.chat.chat_dtos import ChatInputDto
from app.domain.chat.chat_service import get_chat_service
from app.redis.redis import get_redis
from app.utils.token_validation import token_required
from app.domain.shared_chat.shared_chat_service import get_shared_chat_service

chat_router = APIRouter(prefix="/chat")

@chat_router.post('')
async def create_chat(chat: ChatInputDto, chat_service=Depends(get_chat_service), token=Depends(token_required),
                      shared_chat_service=Depends(get_shared_chat_service)):
    try:
        user_auth0_id = token.get('sub')
        result, status_code = chat_service.create_chat(chat, user_auth0_id)

        shared_chat_service.share_chat_with_user_role(user_auth0_id, result['chat_id'])

        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


@chat_router.get('/user/{user_id}')
async def get_chats_by_user_id(user_id: int, chat_service=Depends(get_chat_service), _=Depends(token_required)):
    try:
        result = chat_service.get_chats_by_user_id(user_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


@chat_router.get('/{chat_id}')
async def get_chat(chat_id: int, chat_service=Depends(get_chat_service)):
    try:
        result = chat_service.get_chat_by_id(chat_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


@chat_router.post('/{chat_id}/lock')
async def lock_chat(chat_id: int, token=Depends(token_required), redis=Depends(get_redis)):
    user_id = token.get("sub")
    lock_key = f"lock:chat:{chat_id}"

    acquired = await redis.set(lock_key, user_id, nx=True, ex=300)
    if acquired:
        return JSONResponse(content="Lock adquirido", status_code=status.HTTP_200_OK)
    else:
        raise HTTPException(status_code=status.HTTP_423_LOCKED, detail="Chat ya bloqueado")


@chat_router.post('/{chat_id}/unlock')
async def unlock_chat(chat_id: int, token=Depends(token_required), redis=Depends(get_redis)):
    user_id = token.get("sub")
    lock_key = f"lock:chat:{chat_id}"

    lock_owner = await redis.get(lock_key)
    if lock_owner is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Chat no está bloqueado")

    owner = lock_owner.decode() if isinstance(lock_owner, (bytes, bytearray)) else str(lock_owner)
    if owner != user_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="No es dueño del bloqueo")

    await redis.delete(lock_key)
    return JSONResponse(content="Lock desbloqueado", status_code=status.HTTP_200_OK)

@chat_router.get('/{chat_id}/lock_status')
async def get_lock_status(chat_id: int, token=Depends(token_required), redis=Depends(get_redis)):
    user_id = token.get("sub")
    lock_key = f"lock:chat:{chat_id}"

    lock_owner = await redis.get(lock_key)
    logging.log(logging.INFO, f"{lock_owner == user_id}")
    if not lock_owner:
        return JSONResponse(content={"locked": False}, status_code=status.HTTP_200_OK)
    owner = lock_owner.decode() if isinstance(lock_owner, (bytes, bytearray)) else str(lock_owner)
    return JSONResponse(content={"locked": owner == user_id}, status_code=status.HTTP_200_OK)