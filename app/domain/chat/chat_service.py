from fastapi import Depends

from app.domain.chat.chat_dtos import ChatInputDto
from app.domain.chat.chat_repository import get_chat_repository
from app.domain.user.user_repository import get_user_repository
from app.exceptions import NotFoundException


class ChatService:


    def __init__(self, chat_repository, user_repository):
        self.chat_repository = chat_repository
        self.user_repository = user_repository


    def create_chat(self, chat: ChatInputDto):
        user = self.user_repository.get_user_by_id(chat.user_id)
        if not user:
            raise NotFoundException('Usuario no encontrado')

        new_chat = self.chat_repository.create_chat(chat)
        return {'message': 'Chat creado exitosamente', "chat_id": new_chat.id}, 201


    def get_chat_by_id(self, chat_id: str):
        chat = self.chat_repository.get_chat_by_id(chat_id)
        if not chat:
            raise NotFoundException('Chat no encontrado')
        return {
            "id": chat.id,
            "user_id": chat.user_id,
            "name": chat.name,
            'messages': [ {"id": m.id, "user_id": m.sender_id, "text": m.text} for m in chat.messages]
        }



def get_chat_service(chat_repo=Depends(get_chat_repository), user_repo=Depends(get_user_repository)):
    return ChatService(chat_repo, user_repo)