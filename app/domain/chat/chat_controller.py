from fastapi import APIRouter, Depends, HTTPException, Path
from typing import Annotated


from app.domain.chat.chat_dtos import ChatInputDto, GetChatInputDto
from app.domain.chat.chat_service import get_chat_service
from app.exceptions import BadRequestException

chatRouter = APIRouter(prefix="/chat")

@chatRouter.post('/')
async def create_chat(chat: ChatInputDto, chat_service = Depends(get_chat_service)):
    try:
        result, status_code = chat_service.create_chat(chat)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@chatRouter.get('/{chat_id}')
async def get_chat(chat_id: int, chat_service = Depends(get_chat_service)):
    try:
        result = chat_service.get_chat_by_id(chat_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])