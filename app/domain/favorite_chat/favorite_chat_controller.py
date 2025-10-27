import logging

from fastapi import APIRouter, Depends, HTTPException, status
from starlette.responses import JSONResponse

from app.utils.token_validation import token_required
from app.domain.favorite_chat.favorite_chat_service import get_favorite_chat_service

favorite_chat_router = APIRouter(prefix="/favorite_chat")

@favorite_chat_router.post('/favorite/{chat_id}')
async def favorite_chat(chat_id: int, token=Depends(token_required),
                        favorite_chat_service = Depends(get_favorite_chat_service)):
    try:
        user_auth0_id = token.get('sub')
        favorite_chat_object = await favorite_chat_service.add_favorite(user_auth0_id, chat_id)
        return JSONResponse(content=favorite_chat_object, status_code=status.HTTP_200_OK)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@favorite_chat_router.delete('/favorite/{chat_id}')
async def unfavorite_chat(chat_id: int, token=Depends(token_required),
                          favorite_chat_service = Depends(get_favorite_chat_service)):
    try:
        user_auth0_id = token.get('sub')
        favorite_chat_object = await favorite_chat_service.remove_favorite(user_auth0_id, chat_id)
        return JSONResponse(content=favorite_chat_object, status_code=status.HTTP_200_OK)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@favorite_chat_router.get('/favorites')
async def get_favorite_chats(token=Depends(token_required), favorite_chat_service = Depends(get_favorite_chat_service)):
    try:
        user_auth0_id = token.get('sub')
        result = await favorite_chat_service.get_favorite_chats_by_user_id(user_auth0_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])
