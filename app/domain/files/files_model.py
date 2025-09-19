from app.utils.db import Base
from sqlalchemy import Column, Integer, ForeignKey, String



class File(Base):
    __tablename__ = "files"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    chat_id = Column(Integer, ForeignKey("chat.id"), nullable=False)
    gpt_storage_file_id = Column(String(255), nullable=False, unique=True)

    def __init__(self, name,chat_id, gpt_storage_file_id):
        self.name = name
        self.chat_id = chat_id
        self.gpt_storage_file_id = gpt_storage_file_id

    def serialize(self):
        return {
            'id': self.id,
            'name': self.name,
            'chat_id': self.chat_id,
            'gpt_storage_file_id': self.gpt_storage_file_id,
        }