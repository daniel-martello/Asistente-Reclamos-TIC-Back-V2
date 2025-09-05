from pydantic import BaseModel
from typing import List

class MessageInputDto(BaseModel):
    user_id: str | None = None
    text: str
    object_key: str | None = None
    chat_id: str
    files: List[str]

class MessageDTO:
    def __init__(self, id, user_id, chat_id, text):
        self.id = id
        self.user_id = user_id
        self.chat_id = chat_id
        self.text = text


    def to_dict(self):
        return {
            'message_id': self.id,
            'user_id': self.user_id,
            'chat_id': self.chat_id,
            'text': self.text,
        }
