from fastapi import Depends

from app.domain.message.message_model import Message
from app.utils.db import get_db


class MessageRepository:
    def __init__(self, db):
        self.db = db

    def create_message(self, message):
        message = Message(
            text=message.text,
            chat_id=message.chat_id,
            sender_id=message.user_id,
        )
        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)
        return message

def get_message_repository(db=Depends(get_db)):
    return MessageRepository(db)