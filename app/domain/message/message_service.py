from app.domain.chat.chat_repository import get_chat_repository
from app.domain.message.message_dtos import MessageInputDto, MessageDTO
from app.domain.message.message_repository import get_message_repository
from fastapi import Depends

from app.domain.user.user_repository import get_user_repository
from app.exceptions import NotFoundException
from test import makeRun


class MessageService:

    def __init__(self, message_repository, user_repository, chat_repository):
        self.message_repository = message_repository
        self.user_repository = user_repository
        self.chat_repository = chat_repository

    # I need to make the connection with the ai model here
    async def create_message(self, message: MessageInputDto):
        user = self.user_repository.get_user_by_id(message.user_id)
        if not user:
            raise NotFoundException('Usuario no encontrado')
        chat = self.chat_repository.get_chat_by_id(message.chat_id)
        if not chat:
            raise NotFoundException('Chat no encontrado')
        user_message = self.message_repository.create_message(message)
        user_message_dto = MessageDTO(user_message.id, message.user_id, message.chat_id, message.text)
        ai_response = await makeRun(message.text, message.files)
        ai_message = self.message_repository.create_message(MessageInputDto(text=ai_response, chat_id=message.chat_id, files=message.files))
        ai_message_dto = MessageDTO(ai_message.id, None, ai_message.chat_id, ai_message.text  )
        return {'message': 'Mensajes creados exitosamente', "ai_message": ai_message_dto.to_dict(), "user_message": user_message_dto.to_dict()}, 201


def get_message_service(repo=Depends(get_message_repository), user_repo=Depends(get_user_repository), chat_repo=Depends(get_chat_repository)):
    return MessageService(repo, user_repo, chat_repo)
