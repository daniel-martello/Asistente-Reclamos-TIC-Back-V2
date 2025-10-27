from fastapi import APIRouter, status, HTTPException
from fastapi.responses import JSONResponse

from app.domain.summary.summary_dtos import SummaryInputDto
from fastapi import Depends
from .summary_service import get_summary_service
from ...utils.refresh_lock import refresh_lock
from ...utils.token_validation import token_required

summary_router = APIRouter(prefix="/summary")


@summary_router.put('/{chat_id}')
async def update_summary(chat_id, summary_service = Depends(get_summary_service), token = Depends(token_required)):
    try:
        user_auth0_id = token.get('sub')

        await refresh_lock(chat_id, user_auth0_id)

        result = await summary_service.update_summary(chat_id, user_auth0_id)
        return JSONResponse(content=result, status_code=status.HTTP_200_OK)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@summary_router.get('/{chat_id}')
async def get_summary(chat_id, summary_service = Depends(get_summary_service), _ = Depends(token_required)):
    try:
        result =  summary_service.get_summary_by_chat_id(chat_id)
        return JSONResponse(content=result, status_code=status.HTTP_200_OK)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])
