from pydantic import BaseModel, EmailStr

class UserDto:
    def __init__(self, user):
        self.id = user.id
        self.auth0_id = user.auth0_id
        self.name = user.name
        self.email = user.email
        self.preferences = user.preferences
        self.role = user.role

    def to_dict(self):
        return {
            'id': self.id,
            'auth0_id': self.auth0_id,
            'name': self.name,
            'email': self.email,
            'preferences': self.preferences,
            'role': self.role,
        }


class UserInputDto(BaseModel):
    email: EmailStr
    name: str
    last_name: str