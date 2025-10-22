from sqlalchemy import Column, Integer, ForeignKey, Enum, PrimaryKeyConstraint, UniqueConstraint

from app.utils.db import Base
from ..user.user_model import Role


class SharedChat(Base):
    __tablename__ = "shared_chat"

    id= Column(Integer, primary_key=True, autoincrement=True)
    chat_id=Column(Integer, ForeignKey('chat.id'), nullable=False)
    role=Column(Enum(Role), nullable=False)

    __table_args__ = (
        UniqueConstraint("chat_id", "role", name="uq_shared_chat_chat_id_role"),
    )

    def __init__(self, chat_id, role):
        self.chat_id=chat_id
        self.role=role

    def serialize(self):
        return {
            "id": self.id,  # Add the new id here
            "chat_id": self.chat_id,
            "role": self.role
        }
