from app.utils.db import Base
from sqlalchemy import Column, Integer, DateTime, ForeignKey, Text, String


class Summary(Base):
    __tablename__ = 'summary'
    id = Column(Integer, primary_key=True)
    text = Column(Text, nullable=False)
    chat_id = Column(Integer, ForeignKey('chat.id'), nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)


    def __init__(self, text, chat_id, created_at, updated_at):
        self.text = text
        self.chat_id = chat_id
        self.created_at = created_at
        self.updated_at = updated_at

    def serialize(self):
        return {
            'id': self.id,
            'text': self.text,
            'chat_id': self.chat_id,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
        }