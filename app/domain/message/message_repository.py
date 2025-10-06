from fastapi import Depends

from app.domain.message.message_model import Message
from app.utils.db import get_db


class MessageRepository:
    def __init__(self, db):
        self.db = db

    def create_message(self, message, user_id):
        message = Message(
            text=message.text,
            chat_id=message.chat_id,
            sender_id=user_id,
        )
        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)
        return message

    def get_latest_message_by_chat_id(self, chat_id, amount=100):
        # We grab the latest messages ordered by creation date descending in order to grab context of last messages
        messages = self.db.query(Message).filter_by(chat_id=chat_id).order_by(Message.created.desc()).limit(amount).all()
        return messages



def get_message_repository(db=Depends(get_db)):
    return MessageRepository(db)