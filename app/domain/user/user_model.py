from app.utils.db import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, JSON



# We get all this data from the frontend via Auth0
class User(Base):
    __tablename__ = "user"

    id = Column(Integer, primary_key=True, autoincrement=True)
    auth0_id = Column(String(255), nullable=True, unique=True)
    name = Column(String(255), nullable=True)
    last_name = Column(String(255), nullable=True)
    email = Column(String(255), nullable=False, unique=True)
    created = Column(DateTime(timezone=True), default=datetime.now)
    updated = Column(DateTime(timezone=True), default=datetime.now, onupdate=datetime.now)
    preferences = Column(JSON, nullable=True)

    def __init__(self, email, auth0_id, name, last_name, preferences=None):
        self.auth0_id = auth0_id
        self.name = name
        self.last_name = last_name
        self.email = email
        self.preferences = preferences


    def serialize(self):
        return {
            'id': self.id,
            'email': self.email,
            'auth0_id': self.auth0_id,
            'name': self.name,
            'last_name': self.last_name,
            'preferences': self.preferences,
        }