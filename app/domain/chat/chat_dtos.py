from pydantic import BaseModel

class ChatInputDto(BaseModel):
    name: str


class GetChatInputDto(BaseModel):
    chat_id: str