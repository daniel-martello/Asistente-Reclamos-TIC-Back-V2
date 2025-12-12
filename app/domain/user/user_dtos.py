from pydantic import BaseModel, EmailStr

from app.domain.user.user_model import Role

class UserDto:
    def __init__(self, user):
        self.id = user.id
        self.auth0_id = user.auth0_id
        self.name = user.name
        self.last_name = user.last_name
        self.email = user.email
        self.preferences = user.preferences
        self.role = user.role

    def to_dict(self):
        return {
            'id': self.id,
            'auth0_id': self.auth0_id,
            'name': self.name,
            'last_name': self.last_name,
            'email': self.email,
            'preferences': self.preferences,
            'role': self.role,
        }


class UserInputDto(BaseModel):
    email: EmailStr
    name: str
    last_name: str

class UserAdminViewDto(BaseModel):
    id: int
    email: EmailStr
    name: str
    last_name: str
    role: Role

    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'name': self.name,
            'last_name': self.last_name,
            'role': self.role.value,
        }