from fastapi import APIRouter, HTTPException

from .user_dtos import UserInputDto
from .user_service import get_user_service
from fastapi import Depends, status
from fastapi.responses import JSONResponse


userRouter = APIRouter(prefix="/user")


@userRouter.post('/')
#Making the user:UserInputDto already validates the input data
async def create_user(user: UserInputDto, user_service = Depends(get_user_service)):
    try:
        result, _ = user_service.create_user(user)
        return JSONResponse(content=result, status_code=status.HTTP_201_CREATED)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


@userRouter.get('/{id}')
def get_user(id, user_service = Depends(get_user_service)):
    try:
        result, status_code = user_service.get_user_by_id(id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

