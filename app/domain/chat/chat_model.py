from app.utils.db import Base
from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, ForeignKey, Text, String
from sqlalchemy.orm import relationship



class Chat(Base):
    __tablename__ = "chat"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"))
    name = Column(String, nullable=False)
    vector_store_id = Column(String, nullable=True)
    created = Column(DateTime(timezone=True), default=datetime.now)
    updated = Column(DateTime(timezone=True), default=datetime.now, onupdate=datetime.now)
    messages = relationship('Message', backref='chat', lazy=True)
    files = relationship('File', backref='chat', lazy=True)

    def __init__(self, name, user_id, vector_store_id):
        self.name = name
        self.user_id = user_id
        self.vector_store_id = vector_store_id

    def serialize(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'name': self.name,
            'vector_store_id': self.vector_store_id,
        }