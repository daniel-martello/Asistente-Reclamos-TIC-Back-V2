import enum
from app.utils.db import Base
from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, Enum, String


class Event_type(enum.Enum):
    CHAT_CREATION = "chat_creation"
    FILE_UPLOAD = "file_upload"
    FILE_DELETE = "file_delete"
    MADE_SUMMARY = "made_summary"
    CHANGED_ROLE = "changed_role"

class Log(Base):
    __tablename__ = "log"

    id = Column(Integer, primary_key=True, autoincrement=True)
    description = Column(String(255), nullable=False)
    user_id = Column(Integer, ForeignKey("user.id"))
    chat_id = Column(Integer, ForeignKey("chat.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), default=datetime.utcnow)
    event_type = Column(Enum(Event_type), nullable=False, default=Event_type.CHAT_CREATION)


    def __init__(self, description, user_id, chat_id, event_type=Event_type.CHAT_CREATION):
        self.description = description
        self.user_id = user_id
        self.chat_id = chat_id
        self.event_type = event_type

    def serialize(self):
        return {
            'id': self.id,
            'description': self.description,
            'user_id': self.user_id,
            'chat_id': self.chat_id,
            'created': self.created,
            'event_type': self.event_type.value
        }