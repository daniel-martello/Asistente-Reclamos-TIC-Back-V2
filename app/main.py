from fastapi import FastAPI

from .domain.chat.chat_controller import chatRouter
from .domain.message.message_controller import messageRouter
from .domain.user.user_controller import userRouter

from .domain.chat.chat_model import Chat
# This sets up the database connection and ORM base
from app.utils.db import Base
from app.utils.db import engine
import os
import openai
from dotenv import load_dotenv

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")



# Initialize FastAPI
app = FastAPI()
Base.metadata.create_all(bind=engine)


# Command to run the server:
# uvicorn app.main:app --reload

app.include_router(userRouter, prefix="/api")

app.include_router(messageRouter, prefix="/api")

app.include_router(chatRouter, prefix="/api")

@app.get("/")
def hello_world():
    return "<p>Hello, World!</p>"