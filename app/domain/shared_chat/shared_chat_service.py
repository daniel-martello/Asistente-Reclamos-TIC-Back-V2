from fastapi import Depends

from app.domain.chat.chat_service import get_chat_service
from app.domain.shared_chat.shared_chat_repository import get_shared_chat_repository
from app.domain.user.user_model import Role
from app.domain.user.user_service import get_user_service
from app.exceptions import NotFoundException
from app.exceptions.not_found import UnauthorizedShareException
from app.utils.role_validator import check_if_role_exists


class SharedChatService:
    def __init__(self, shared_chat_repository, user_service, chat_service):
        self.shared_chat_repository = shared_chat_repository
        self.user_service = user_service
        self.chat_service = chat_service

    async def share_chat(self, user_auth0_id, chat_id, role):
        user_id = self.user_service.get_user_id_by_auth0_id(user_auth0_id)
        if user_id is None:
            raise NotFoundException('Usuario no encontrado')
        chat = self.chat_service.get_chat_by_id(chat_id)
        if chat is None:
            raise NotFoundException('Chat no encontrado')

        role_exists = check_if_role_exists(role)
        if not role_exists:
            raise UnauthorizedShareException('Rol inválido')

        if role == Role.UNASSIGNED:
            raise UnauthorizedShareException("Debe tener un rol asignado para compartir chats")

        shared_chat = self.shared_chat_repository.get_shared_chat(chat_id, role)
        if shared_chat:
            return {
                'message': 'Chat ya compartido con ese rol',
                'id': shared_chat.id
            }, 203
        else:
            new_shared_chat = self.shared_chat_repository.create_new_shared_chat(chat_id, role)
            return {
                'message': 'Chat compartido exitosamente',
                'id': new_shared_chat.id
            }, 201

    def is_chat_shared(self, chat_id):
        shared_chat = self.shared_chat_repository.find_shared_chat_by_chat_id(chat_id)
        if shared_chat:
            return True
        return False

    def share_chat_with_user_role(self, user_auth0_id, chat_id):
        user = self.user_service.get_user_by_auth0_id(user_auth0_id)
        if user is None:
            raise NotFoundException('Usuario no encontrado')
        chat = self.chat_service.get_chat_by_id(chat_id)
        if chat is None:
            raise NotFoundException('Chat no encontrado')

        user_role = user.role
        self.shared_chat_repository.create_new_shared_chat(chat_id, user_role)

    def get_shared_chats_by_user_role(self,user_id):
        user, _ = self.user_service.get_user_by_id(user_id)
        if user is None:
            raise NotFoundException('Usuario no encontrado')
        user_role = user.role

        shared_chats = self.shared_chat_repository.get_shared_chats_by_role(user_role)
        result = []
        for shared_chat in shared_chats:
            chat = self.chat_service.get_chat_by_id(shared_chat.chat_id)
            if str(chat['user_id']) != user_id:
                result.append(chat)
        return result




def get_shared_chat_service(
    shared_chat_repository=Depends(get_shared_chat_repository),
    user_service=Depends(get_user_service),
    chat_service=Depends(get_chat_service)
):
    return SharedChatService(shared_chat_repository, user_service, chat_service)
