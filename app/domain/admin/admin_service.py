from fastapi import Depends

from app.domain.user.user_dtos import UserAdminViewDto
from app.domain.user.user_model import Role
from app.domain.user.user_service import get_user_service
from app.exceptions import NotFoundException
from app.exceptions.unauthorized import UnauthorizedException
from app.utils.role_validator import check_if_role_exists


class AdminService:
    def __init__(self, user_service):
        self.user_service = user_service

    def is_user_admin(self, user_auth0_id):
        user = self.user_service.get_user_by_auth0_id(user_auth0_id)
        user_role = user.role
        if user_role != Role.ADMIN:
            raise UnauthorizedException(message="User must be admin")
        return True

    def get_users(self):
        users = self.user_service.get_users()
        if users:
            return [UserAdminViewDto(
                id=user.id,
                email=user.email,
                name=user.name,
                last_name=user.last_name,
                role=user.role
            ) for user in users]
        else:
            return []

    def change_user_role(self, user_id, new_role):
        if not check_if_role_exists(new_role):
            raise ValueError
        user = self.user_service.change_user_role(user_id, new_role)
        if user is None:
            raise NotFoundException(message="User not found")
        return user


def get_admin_service(user_service=Depends(get_user_service)):
    return AdminService(user_service)
