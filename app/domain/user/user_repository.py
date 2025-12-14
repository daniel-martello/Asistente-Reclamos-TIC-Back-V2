from fastapi import Depends

from app.domain.user.user_dtos import UserDto
from app.domain.user.user_model import User
from app.utils.db import get_db


class UserRepository:
    def __init__(self, db):
        self.db = db

    def create_user(self, user, auth0_id):
        user = User(
            email=user.email,
            auth0_id=auth0_id,
            name=user.name,
            last_name=user.last_name,
        )
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def get_user_by_id(self, id):
        user = self.db.get(User, id)
        if not user:
            return None
        return UserDto(user)

    def get_user_by_email(self, email):
        user = self.db.query(User).filter(User.email == email).first()
        if not user:
            return None
        return UserDto(user)

    def get_user_by_auth0_id(self, auth0_id):
        user = self.db.query(User).filter(User.auth0_id == auth0_id).first()
        if not user:
            return None
        return user

    def get_users(self):
        users = self.db.query(User).all()
        return users

    def update_user_role(self, user_id, role):
        user = self.db.query(User).filter(User.id == user_id).first()
        user.role = role
        self.db.commit()
        self.db.refresh(user)
        return user

def get_user_repository(db=Depends(get_db)):
    return UserRepository(db)