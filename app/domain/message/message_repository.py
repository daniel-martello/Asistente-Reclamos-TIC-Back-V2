from fastapi import Depends
from sqlalchemy.orm import joinedload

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

    def get_latest_message_by_chat_id(self, chat_id, amount=None):
        # Query the messages ordered by creation date descending
        query = self.db.query(Message).options(joinedload(Message.user)).filter_by(chat_id=chat_id).order_by(Message.created.desc())

        # Apply limit only if amount is provided
        if amount is not None:
            query = query.limit(amount)

        messages = query.all()
        return messages

    def get_paginated_messages_by_chat_id(self, chat_id, page=1, page_size=20):
        offset = (page - 1) * page_size
        messages = (
            self.db.query(Message)
            .options(joinedload(Message.user))
            .filter_by(chat_id=chat_id)
            .order_by(Message.created.desc())
            .offset(offset)
            .limit(page_size)
            .all()
        )
        return messages



def get_message_repository(db=Depends(get_db)):
    return MessageRepository(db)