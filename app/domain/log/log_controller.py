from fastapi import APIRouter, Depends, HTTPException

from app.domain.log.log_service import get_log_service
from app.utils.token_validation import token_required

log_router = APIRouter(prefix="/log")

@log_router.get('/{chat_id}')
async def get_logs(chat_id, log_service = Depends(get_log_service), _ = Depends(token_required)):
    try:
        result = log_service.get_logs_by_chat_id(chat_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])
