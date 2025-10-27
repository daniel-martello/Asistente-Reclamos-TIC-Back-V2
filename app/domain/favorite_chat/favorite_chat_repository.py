from fastapi import Depends

from app.domain.favorite_chat.favorite_chat_model import FavoriteChat
from app.utils.db import get_db


class FavoriteChatRepository:
    def __init__(self, db):
        self.db = db

    def create_or_favorite_chat(self, user_id, chat_id):
        favorite_chat = self.db.query(FavoriteChat).filter_by(user_id=user_id, chat_id=chat_id).first()
        if not favorite_chat:
            favorite_chat = FavoriteChat(
                user_id=user_id,
                chat_id=chat_id,
                is_favorite=True
            )
            self.db.add(favorite_chat)
        else:
            favorite_chat.is_favorite = True
        self.db.commit()
        self.db.refresh(favorite_chat)
        return favorite_chat

    def get_favorite_chats_by_user_id(self, user_id):
        favorite_chats = self.db.query(FavoriteChat).filter_by(user_id=user_id).all()
        if not favorite_chats:
            return []
        return favorite_chats

    def unfav_chat(self, favorite_chat_id):
        favorite_chat = self.db.query(FavoriteChat).filter_by(id=favorite_chat_id).first()
        if favorite_chat:
            favorite_chat.is_favorite = False
            self.db.commit()
            self.db.refresh(favorite_chat)
        return favorite_chat

    def get_favorite_chat(self, user_id, chat_id):
        favorite_chat = self.db.query(FavoriteChat).filter_by(user_id=user_id, chat_id=chat_id).first()
        if not favorite_chat:
            return None
        return favorite_chat


def get_favorite_chat_repository(db=Depends(get_db)):
    return FavoriteChatRepository(db)