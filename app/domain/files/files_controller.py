from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.responses import JSONResponse

from app.domain.files.files_dtos import FilesInputDto, FilesDeleteInputDto
from app.domain.files.files_service import get_file_service
from app.utils.token_validation import token_required

file_router = APIRouter(prefix="/file")


@file_router.post('')
async def upload_files(files: FilesInputDto, file_service = Depends(get_file_service), token = Depends(token_required)):
    try:
        user_auth0_id = token.get('sub')
        result = file_service.save_files(files, user_auth0_id)
        return JSONResponse(content=result, status_code=status.HTTP_201_CREATED)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


@file_router.delete('')
async def upload_files(files: FilesDeleteInputDto, file_service=Depends(get_file_service), token = Depends(token_required)):
    try:
        user_auth0_id = token.get('sub')
        result = file_service.delete_files(files, user_auth0_id)
        return JSONResponse(content=result, status_code=status.HTTP_200_OK)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


@file_router.get('/{chat_id}')
async def get_files(chat_id, file_service=Depends(get_file_service), _ = Depends(token_required)):
    try:
        result = file_service.get_files_by_chat_id(chat_id)
        return JSONResponse(content=result, status_code=status.HTTP_200_OK)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])