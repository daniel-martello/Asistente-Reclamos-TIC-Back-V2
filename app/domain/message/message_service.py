from app.ai.runner import agent_run
from app.domain.chat.chat_repository import get_chat_repository
from app.domain.files.files_service import get_file_service
from app.domain.message.message_dtos import MessageInputDto, MessageDTO
from app.domain.message.message_repository import get_message_repository
from fastapi import Depends

from app.domain.user.user_service import get_user_service
from app.exceptions import NotFoundException


class MessageService:

    def __init__(self, message_repository, user_service, chat_repository, file_service):
        self.message_repository = message_repository
        self.user_service = user_service
        self.chat_repository = chat_repository
        self.file_service = file_service

    # I need to make the connection with the ai model here
    async def create_message(self, message: MessageInputDto, user_auth0_id: str):
        user_id = self.user_service.get_user_id_by_auth0_id(user_auth0_id)
        if not user_id:
            raise NotFoundException('Usuario no encontrado')
        chat = self.chat_repository.get_chat_by_id(message.chat_id)
        if not chat:
            raise NotFoundException('Chat no encontrado')
        # Get files associated with the chat
        files = self.file_service.get_files_storage_ids_by_chat_id(message.chat_id)
        # Get previous messages in the chat
        previous_messages = self.message_repository.get_latest_message_by_chat_id(message.chat_id, amount=6)
        # Organize messages by user and ai
        message_history = self.organize_messages(previous_messages)
        # Create user message
        user_message = self.message_repository.create_message(message, user_id)
        user_message_dto = MessageDTO(user_message.id, user_id, message.chat_id, message.text)
        # Make AI call
        ai_response = await agent_run(message_history + "\nThis is the new prompt made by the user:\n " + message.text,
                                      files, message.agent_type, chat.id, chat.vector_store_id)
        # Create AI message
        ai_message = self.message_repository.create_message(
            MessageInputDto(text=ai_response, chat_id=message.chat_id, agent_type='summary'), None)
        ai_message_dto = MessageDTO(ai_message.id, None, ai_message.chat_id, ai_message.text)
        # Return both messages
        return {'message': 'Mensajes creados exitosamente', "ai_message": ai_message_dto.to_dict(),
                "user_message": user_message_dto.to_dict()}, 201

    def organize_messages(self, previous_messages):
        # Organize messages by user and ai
        message_history = 'This is the conversation history:\n'
        for msg in reversed(previous_messages):
            if msg.sender_id:
                message_history += f"{{'role': 'user', 'content': '{msg.text}'}}\n"
            else:
                message_history += f"{{'role': 'assistant', 'content': '{msg.text}'}}\n"
        return message_history

    def get_latest_messages_by_chat_id(self, chat_id: str, amount):
        chat = self.chat_repository.get_chat_by_id(chat_id)
        if not chat:
            raise NotFoundException('Chat no encontrado')
        messages = reversed(self.message_repository.get_latest_message_by_chat_id(chat_id, amount))
        return [MessageDTO(m.id, m.sender_id, m.chat_id, m.text, (m.user and m.user.name) or None,
                           (m.user and m.user.last_name) or None).to_dict() for m in messages]

    def get_paginated_messages_by_chat_id(self, chat_id, page=1, page_size=20):
        chat = self.chat_repository.get_chat_by_id(chat_id)
        if not chat:
            raise NotFoundException('Chat no encontrado')
        messages = self.message_repository.get_paginated_messages_by_chat_id(chat_id, page, page_size)
        return [
            {
                "id": m.id,
                "chat_id": m.chat_id,
                "text": m.text,
                "user": {
                    "id": m.user.id,
                    "name": m.user.name,
                    "last_name": m.user.last_name,
                } if m.user else None,
            }
            for m in messages
        ]


def get_message_service(repo=Depends(get_message_repository), user_service=Depends(get_user_service),
                        chat_repo=Depends(get_chat_repository), file_service=Depends(get_file_service)):
    return MessageService(repo, user_service, chat_repo, file_service)
