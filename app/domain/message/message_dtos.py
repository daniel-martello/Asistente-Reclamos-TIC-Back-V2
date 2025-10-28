from pydantic import BaseModel
from typing import List

class MessageInputDto(BaseModel):
    text: str | None = None
    chat_id: str
    agent_type: str

class MessageDTO:
    def __init__(self, id, user_id, chat_id, text, user_name='', user_last_name=''):
        self.id = id
        self.user_id = user_id
        self.user_name = user_name
        self.user_last_name = user_last_name
        self.chat_id = chat_id
        self.text = text


    def to_dict(self):
        return {
            'message_id': self.id,
            'user_id': self.user_id,
            'user_name': self.user_name,
            'user_last_name': self.user_last_name,
            'chat_id': self.chat_id,
            'text': self.text,
        }
