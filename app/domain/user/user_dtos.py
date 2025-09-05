from pydantic import BaseModel, EmailStr

class UserDto:
    def __init__(self, user):
        self.id = user.id
        self.auth0_id = user.auth0_id
        self.name = user.name
        self.email = user.email
        self.preferences = user.preferences

    def to_dict(self):
        return {
            'id': self.id,
            'auth0_id': self.auth0_id,
            'name': self.name,
            'email': self.email,
            'preferences': self.preferences
        }


class UserInputDto(BaseModel):
    email: EmailStr
    auth0_id: str
    name: str
    last_name: str