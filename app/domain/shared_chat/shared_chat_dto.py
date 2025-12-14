from pydantic import BaseModel

from app.domain.user.user_model import Role
class RoleInput(BaseModel):
    role: Role