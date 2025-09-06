from pydantic import BaseModel

class ChatInputDto(BaseModel):
    name: str
    user_id: str


class GetChatInputDto(BaseModel):
    chat_id: str