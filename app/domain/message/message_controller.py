from fastapi import APIRouter, HTTPException, Depends, status

from app.domain.message.message_dtos import MessageInputDto
from app.domain.message.message_service import get_message_service
from fastapi.responses import JSONResponse
from app.utils.token_validation import token_required

message_router = APIRouter(prefix="/message")

@message_router.post('/')
async def create_message(message: MessageInputDto, message_service = Depends(get_message_service), token = Depends(token_required)):
    try:
        user_auth0_id = token.get('sub')
        result, _ = await message_service.create_message(message, user_auth0_id)
        return JSONResponse(content=result, status_code=status.HTTP_201_CREATED)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


