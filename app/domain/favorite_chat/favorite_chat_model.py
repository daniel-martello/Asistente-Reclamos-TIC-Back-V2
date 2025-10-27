from sqlalchemy import Column, Integer, ForeignKey, Boolean, UniqueConstraint

from app.utils.db import Base


class FavoriteChat(Base):
    __tablename__ = "favorite_chat"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("user.id"), nullable=False)
    chat_id = Column(Integer, ForeignKey("chat.id"), nullable=False)
    is_favorite = Column(Boolean, nullable=False, default=True)

    __table_args__ = (
        UniqueConstraint("user_id", "chat_id", name="uq_favorite_chat_user_id_chat_id"),
    )

    def __init__(self, user_id, chat_id, is_favorite=True):
        self.user_id = user_id
        self.chat_id = chat_id
        self.is_favorite = is_favorite


    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "chat_id": self.chat_id,
            "is_favorite": self.is_favorite
        }