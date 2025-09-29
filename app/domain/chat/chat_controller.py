from fastapi import APIRouter, Depends, HTTPException


from app.domain.chat.chat_dtos import ChatInputDto
from app.domain.chat.chat_service import get_chat_service
from app.utils.token_validation import token_required

chat_router = APIRouter(prefix="/chat")

@chat_router.post('/')
async def create_chat(chat: ChatInputDto, chat_service = Depends(get_chat_service), token = Depends(token_required)):
    try:
        user_auth0_id = token.get('sub')
        result, status_code = chat_service.create_chat(chat, user_auth0_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@chat_router.get('/user/{user_id}')
async def get_chats_by_user_id(user_id: int, chat_service = Depends(get_chat_service), _ = Depends(token_required)):
    try:
        result = chat_service.get_chats_by_user_id(user_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@chat_router.get('/{chat_id}')
async def get_chat(chat_id: int, chat_service = Depends(get_chat_service), _ = Depends(token_required)):
    try:
        result = chat_service.get_chat_by_id(chat_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])