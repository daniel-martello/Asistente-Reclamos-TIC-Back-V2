from fastapi import Depends

from app.ai.runner import create_vector_store
from app.domain.chat.chat_dtos import ChatInputDto
from app.domain.chat.chat_repository import get_chat_repository
from app.domain.log.log_model import Log, Event_type
from app.domain.log.log_service import get_log_service
from app.domain.message.message_service import get_message_service
from app.domain.user.user_service import get_user_service
from app.exceptions import NotFoundException


def return_chats(chats):
    if not chats:
        return []
    return [{
        "id": chat.id,
        "user_id": chat.user_id,
        "name": chat.name,
        "vector_store_id": chat.vector_store_id,
        'messages': [ {"id": m.id, "user_id": m.sender_id, "text": m.text} for m in chat.messages]
    } for chat in chats]


class ChatService:


    def __init__(self, chat_repository, user_service, message_service, logging_service):
        self.chat_repository = chat_repository
        self.user_service = user_service
        self.message_service = message_service
        self.logging_service = logging_service


    def create_chat(self, chat: ChatInputDto, user_auth0_id: str):
        id = self.user_service.get_user_id_by_auth0_id(user_auth0_id)
        if not id:
            raise NotFoundException('Usuario no encontrado')
        vector_store_id = create_vector_store(chat.name)
        new_chat = self.chat_repository.create_chat(chat, id, vector_store_id)
        log = Log('creó el chat', id, new_chat.id, Event_type.CHAT_CREATION)
        self.logging_service.create_log(log)
        return {'message': 'Chat creado exitosamente', "chat_id": new_chat.id, "vector_store_id": new_chat.vector_store_id}, 201


    def get_chat_by_id(self, chat_id: str):
        chat = self.chat_repository.get_chat_by_id(chat_id)
        if not chat:
            raise NotFoundException('Chat no encontrado')
        messages = self.message_service.get_latest_messages_by_chat_id(chat_id, None)
        return {
            "id": chat.id,
            "user_id": chat.user_id,
            "name": chat.name,
            'messages': messages,
            "vector_store_id": chat.vector_store_id
        }

    def get_chats_by_user_id(self, user_id: int):
        chats = self.chat_repository.get_chats_by_user_id(user_id)
        return return_chats(chats)


    def get_files_storage_ids_by_chat_id(self, chat_id: str):
        chat = self.chat_repository.get_chat_by_id(chat_id)
        if not chat:
            raise NotFoundException('Chat no encontrado')
        files = self.chat_repository.get_files_by_chat_id(chat_id)
        return [f.gpt_storage_file_id for f in files]

    def get_chats_by_chat_id_exclude_user_id(self, chat_id, user_id):
        chats = self.chat_repository.get_chats_by_id_exclude_user_id(chat_id, user_id)
        return return_chats(chats)


def get_chat_service(chat_repo=Depends(get_chat_repository), user_service=Depends(get_user_service), message_service=Depends(get_message_service), logging_service = Depends(get_log_service)):
    return ChatService(chat_repo, user_service, message_service, logging_service)