from fastapi import Depends

from app.domain.user.user_service import get_user_service
from app.domain.chat.chat_service import get_chat_service
from app.domain.favorite_chat.favorite_chat_repository import get_favorite_chat_repository
from app.exceptions import NotFoundException


class FavoriteChatService:
    def __init__(self, repository, user_service, chat_service):
        self.repository = repository
        self.user_service = user_service
        self.chat_service = chat_service

    async def add_favorite(self, user_auth0_id, chat_id):
        try:
            self.check_if_user_and_chat_exist(user_auth0_id, chat_id)
            user_id = self.user_service.get_user_id_by_auth0_id(user_auth0_id)
            return  self.repository.create_or_favorite_chat(user_id, chat_id).id
        except NotFoundException as e:
            raise e

    async def remove_favorite(self, user_auth0_id, chat_id):
        try:
            self.check_if_user_and_chat_exist(user_auth0_id, chat_id)
            user_id = self.user_service.get_user_id_by_auth0_id(user_auth0_id)
            favorite_chat = self.repository.get_favorite_chat(user_id, chat_id)
            return  self.repository.unfav_chat(favorite_chat.id).id
        except NotFoundException as e:
            raise e

    async def get_favorite_chats_by_user_id(self, user_auth0_id):
        user = self.user_service.get_user_by_auth0_id(user_auth0_id)
        if user is None:
            raise NotFoundException('Usuario no encontrado')
        return  self.repository.get_favorite_chats_by_user_id(user.id)


    def check_if_user_and_chat_exist(self, user_auth0_id, chat_id):
        user = self.user_service.get_user_by_auth0_id(user_auth0_id)
        if user is None:
            raise NotFoundException('Usuario no encontrado')
        chat = self.chat_service.get_chat_by_id(chat_id)
        if chat is None:
            raise NotFoundException('Chat no encontrado')
        return True


def get_favorite_chat_service(repository=Depends(get_favorite_chat_repository),
                              user_service=Depends(get_user_service),
                              chat_service=Depends(get_chat_service)):
    return FavoriteChatService(repository, user_service, chat_service)
