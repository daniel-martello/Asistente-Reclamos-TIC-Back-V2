from fastapi import FastAPI

from .domain.chat.chat_controller import chat_router
from .domain.files.files_controller import file_router
from .domain.message.message_controller import message_router
from .domain.user.user_controller import  user_router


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

app.include_router(user_router, prefix="/api")

app.include_router(message_router, prefix="/api")

app.include_router(chat_router, prefix="/api")

app.include_router(file_router, prefix="/api")

@app.get("/")
def hello_world():
    return "<p>Hello, World!</p>"