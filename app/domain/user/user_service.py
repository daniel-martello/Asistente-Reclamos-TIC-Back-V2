from fastapi import Depends

from .user_dtos import UserDto
from .user_repository import get_user_repository
from ...exceptions import *


class UserService:

    def __init__(self, user_repository):
        self.user_repository = user_repository

    def create_user(self, data):

        if self.user_repository.get_user_by_email(data.email):
            raise ConflictException('El email ya está en uso')

        user = self.user_repository.create_user(data)

        return {'message': 'Usuario registrado exitosamente', "id": user.id}, 201


    def get_user_by_id(self, user_id):
        user = self.user_repository.get_user_by_id(user_id)
        if not user:
            raise NotFoundException('Usuario no encontrado')

        return UserDto(user), 200

def get_user_service(repo=Depends(get_user_repository)):
    return UserService(repo)