from fastapi import Depends

from .user_dtos import UserDto
from .user_repository import get_user_repository
from ...exceptions import *


class UserService:

    def __init__(self, user_repository):
        self.user_repository = user_repository

    def create_user(self, user_input, user_auth0_id):
        existing_user = self.user_repository.get_user_by_email(user_input.email)

        if existing_user:
            # User already exists
            return {
                'message': 'Usuario ya registrado',
                'id': existing_user.id
            }, 203

        # Create new user
        user = self.user_repository.create_user(user_input, user_auth0_id)
        return {
            'message': 'Usuario registrado exitosamente',
            'id': user.id
        }, 201


    def get_user_by_id(self, user_id):
        user = self.user_repository.get_user_by_id(user_id)
        if not user:
            raise NotFoundException('Usuario no encontrado')

        return UserDto(user), 200


    def get_user_id_by_auth0_id(self, auth0_id):
        user = self.get_user_by_auth0_id(auth0_id)
        return user.id

    def get_user_by_auth0_id(self, auth0_id):
        user = self.user_repository.get_user_by_auth0_id(auth0_id)
        if not user:
            raise NotFoundException('Usuario no encontrado')

        return UserDto(user)

    def get_users(self):
        users = self.user_repository.get_users()
        if not users:
            return []
        else:
            return [UserDto(user) for user in users]

    def change_user_role(self, user_id, role):
        return self.user_repository.update_user_role(user_id, role)


    def get_me(self, auth0_id):
        print("Getting user with auth0_id:", auth0_id)
        user = self.user_repository.get_user_by_auth0_id(auth0_id)
        if not user:
            raise NotFoundException('Usuario no encontrado')
        return UserDto(user), 200

def get_user_service(repo=Depends(get_user_repository)):
    return UserService(repo)