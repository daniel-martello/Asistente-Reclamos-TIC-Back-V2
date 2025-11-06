from sqlalchemy.orm import joinedload

from app.utils.db import get_db
from fastapi import Depends
from .chat_model import Chat

class ChatRepository:

    def __init__(self, db):
        self.db = db

    def create_chat(self, chat, user_id, vector_store_id):
        new_chat = Chat(
            user_id=user_id,
            name=chat.name,
            vector_store_id=vector_store_id
        )
        self.db.add(new_chat)
        self.db.commit()
        self.db.refresh(new_chat)
        return new_chat


    def get_chat_by_id(self, id):
        chat = self.db.query(Chat).options(joinedload(Chat.messages)).filter_by(id=id).first()
        if not chat:
            return None
        return chat

    def get_chats_by_user_id(self, user_id):
        chats = self.db.query(Chat).options(joinedload(Chat.messages)).filter_by(user_id=user_id).all()
        if not chats:
            return  []
        return chats

    def get_files_by_chat_id(self, chat_id):
        chat = self.db.query(Chat).options(joinedload(Chat.files)).filter_by(id=chat_id).first()
        if not chat:
            return None
        return chat.files

    def get_chats_by_id_exclude_user_id(self, chat_id, user_id):
        chats = self.db.query(Chat)\
        .options(joinedload(Chat.messages))\
        .filter(Chat.id==chat_id)\
        .filter(Chat.user_id!=user_id)\
        .all()
        if not chats:
            return  []
        return chats

def get_chat_repository(db=Depends(get_db)):
    return ChatRepository(db)