from app.utils.db import Base
from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, Text, String


class Chat(Base):
    __tablename__ = "chat"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    created = Column(DateTime(timezone=True), default=datetime.now)
    updated = Column(DateTime(timezone=True), default=datetime.now, onupdate=datetime.now)


    def __init__(self, name):
        self.name = name

    def serialize(self):
        return {
            'id': self.id,
            'name': self.name,
        }