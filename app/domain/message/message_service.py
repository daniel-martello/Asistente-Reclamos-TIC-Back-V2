from app.domain.message.message_dtos import MessageInputDto, MessageDTO
from app.domain.message.message_repository import get_message_repository
from fastapi import Depends
from test import makeRun


class MessageService:

    def __init__(self, message_repository):
        self.message_repository = message_repository

    # I need to make the connection with the ai model here
    async def create_message(self, message: MessageInputDto):

        try:
            user_message = self.message_repository.create_message(message)
            user_message_dto = MessageDTO(user_message.id, message.user_id, message.chat_id, message.text)
            ai_response = await makeRun(message.text, message.files)
            ai_message = self.message_repository.create_message(MessageInputDto(text=ai_response, chat_id=message.chat_id, files=message.files))
            ai_message_dto = MessageDTO(ai_message.id, None, ai_message.chat_id, ai_message.text  )
            return {'message': 'Mensajes creados exitosamente', "ai_message": ai_message_dto.to_dict(), "user_message": user_message_dto.to_dict()}, 201
        except Exception as e:
            print(e)
            return {'message': 'Error creando mensaje.'}, 500






def get_message_service(repo=Depends(get_message_repository)):
    return MessageService(repo)
