from pydantic import BaseModel

from app.domain.user.user_model import Role
class ShareChatDTO(BaseModel):
    role: Role