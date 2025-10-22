import logging

from fastapi import APIRouter, Depends, HTTPException
from starlette.responses import JSONResponse

from app.domain.shared_chat.shared_chat_dto import ShareChatDTO
from app.domain.shared_chat.shared_chat_service import get_shared_chat_service
from app.utils.token_validation import token_required

shared_chat_router = APIRouter(prefix="/shared_chat")

@shared_chat_router.get('/user/{user_id}')
async def get_shared_chats_by_user_id(user_id, shared_chat_service=Depends(get_shared_chat_service),
                     _=Depends(token_required)):
    try:
        result = shared_chat_service.get_shared_chats_by_user_role(user_id)
        return JSONResponse(content=result, status_code=200)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@shared_chat_router.put('/{chat_id}')
async def share_chat(chat_id, role_input: ShareChatDTO, shared_chat_service=Depends(get_shared_chat_service),
                     token=Depends(token_required)):
    try:
        user_auth0_id = token.get('sub')
        role = role_input.role
        result, status = await shared_chat_service.share_chat(user_auth0_id, chat_id, role)
        return JSONResponse(content=result, status_code=status)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@shared_chat_router.get('/{chat_id}')
async def is_chat_shared(chat_id, shared_chat_service=Depends(get_shared_chat_service),
                     token=Depends(token_required)):
    try:
        user_auth0_id = token.get('sub')
        result, status = await shared_chat_service.is_chat_shared(user_auth0_id, chat_id)
        return JSONResponse(content=result, status_code=status)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])



