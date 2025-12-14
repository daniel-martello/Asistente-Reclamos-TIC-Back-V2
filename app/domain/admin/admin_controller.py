from fastapi import APIRouter, Depends, HTTPException
from starlette.responses import JSONResponse

from app.domain.admin.admin_service import get_admin_service
from app.domain.shared_chat.shared_chat_dto import RoleInput
from app.exceptions.unauthorized import UnauthorizedException
from app.utils.token_validation import token_required

admin_router = APIRouter(prefix="/admin")

@admin_router.get('/get_users')
async def get_users(admin_service=Depends(get_admin_service), token=Depends(token_required)):
    auth0_id = token.get('sub')
    try:
        if admin_service.is_user_admin(auth0_id):
            return admin_service.get_users()
    except UnauthorizedException:
        raise HTTPException(status_code=403, detail="User must be admin to access this resource")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@admin_router.put('/change_role/{user_id}')
async def change_user_role(user_id, role_input: RoleInput, admin_service=Depends(get_admin_service), token=Depends(token_required)):
    auth0_id = token.get('sub')
    try:
        if admin_service.is_user_admin(auth0_id):
            role = role_input.role
            return  admin_service.change_user_role(user_id, role)

    except ValueError:
        raise HTTPException(status_code=404, detail="Role not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))









