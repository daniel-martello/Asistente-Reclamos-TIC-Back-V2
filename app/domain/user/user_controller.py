from fastapi import APIRouter, HTTPException
from fastapi import Depends, status
from fastapi.responses import JSONResponse

from .user_dtos import UserInputDto
from .user_model import Role
from .user_service import get_user_service
from ...utils.token_validation import token_required

user_router = APIRouter(prefix="/user")


@user_router.put('')
#Making the user:UserInputDto already validates the input data
async def create_user(user: UserInputDto, user_service = Depends(get_user_service), token = Depends(token_required)):
    try:
        auth0_id = token.get('sub')
        result, _ = user_service.create_user(user, auth0_id)
        return JSONResponse(content=result, status_code=status.HTTP_201_CREATED)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])

@user_router.get('/me')
def get_me(user_service = Depends(get_user_service), token = Depends(token_required)):
    try:
        auth0_id = token.get('sub')
        result, status_code = user_service.get_me(auth0_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


@user_router.get('/{id}')
def get_user(id, user_service = Depends(get_user_service)):
    try:
        result, status_code = user_service.get_user_by_id(id)
        return result
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])




@user_router.put('/admin/{id}')
def make_admin(id, user_service = Depends(get_user_service)):
    try:
        role = Role.ADMIN
        return user_service.change_user_role(id, role)
    except Exception as e:
        raise HTTPException(status_code=e.args[1], detail=e.args[0])


