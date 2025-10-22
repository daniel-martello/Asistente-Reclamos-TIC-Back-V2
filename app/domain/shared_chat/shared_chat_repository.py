from fastapi import Depends

from app.domain.shared_chat.shared_chat_model import SharedChat
from app.domain.user.user_model import Role
from app.utils.db import get_db

class SharedChatRepository:
    def __init__(self, db):
        self.db = db

    def create_new_shared_chat(self, chat_id, role: Role):
        shared_chat = SharedChat(
            chat_id=chat_id,
            role=role
        )
        self.db.add(shared_chat)
        self.db.commit()
        self.db.refresh(shared_chat)
        return shared_chat

    def get_shared_chat(self, chat_id, role: Role):
        shared_chat = self.db.query(SharedChat).filter_by(chat_id=chat_id, role=role).first()
        if not shared_chat:
            return None
        return shared_chat

    def find_shared_chat_by_chat_id(self, chat_id):
        shared_chat = self.db.query(SharedChat).filter_by(chat_id=chat_id).first()
        if not shared_chat:
            return None
        return shared_chat

    def get_shared_chats_by_role(self, role: Role):
        shared_chats = self.db.query(SharedChat).filter_by(role=role).all()
        return shared_chats



def get_shared_chat_repository(db=Depends(get_db)):
    return SharedChatRepository(db)