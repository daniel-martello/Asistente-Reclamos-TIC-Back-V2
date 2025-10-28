from datetime import datetime

from sqlalchemy.orm import relationship

from app.utils.db import Base
from sqlalchemy import Column, Integer, DateTime, ForeignKey, Text, String


class Message(Base):
    __tablename__ = "message"

    id = Column(Integer, primary_key=True, autoincrement=True)
    sender_id = Column(Integer, ForeignKey("user.id"), nullable=True)
    chat_id = Column(Integer, ForeignKey("chat.id"), nullable=False)
    text = Column(Text, nullable=True)
    created = Column(DateTime(timezone=True), default=datetime.now)
    updated = Column(DateTime(timezone=True), default=datetime.now, onupdate=datetime.now)

    user = relationship('User', backref='message', lazy=True)


    def __init__(self, text, sender_id, chat_id):
        self.text = text
        self.sender_id = sender_id
        self.chat_id = chat_id


    def serialize(self):
        return {
            'id': self.id,
            'sender_id': self.sender_id,
            'chat_id': self.chat_id,
            'text': self.text,
        }
