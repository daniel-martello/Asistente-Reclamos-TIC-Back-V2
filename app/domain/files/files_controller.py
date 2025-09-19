from typing import List

from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.responses import JSONResponse


from app.domain.files.files_dtos import FilesInputDto
from app.domain.files.files_service import get_file_service

file_router = APIRouter(prefix="/file")



@file_router.post('/')
async def upload_files(files: FilesInputDto, file_service = Depends(get_file_service)):
    try:
        result = file_service.save_files(files)
        return JSONResponse(content=result, status_code=status.HTTP_201_CREATED)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


@file_router.delete('/')
async def upload_files(files: FilesInputDto, file_service=Depends(get_file_service)):
    try:
        result = file_service.delete(files)
        return JSONResponse(content=result, status_code=status.HTTP_200_OK)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])
