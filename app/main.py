from fastapi import FastAPI

from .domain.admin.admin_controller import admin_router
from .domain.chat.chat_controller import chat_router
from .domain.favorite_chat.favorite_chat_controller import favorite_chat_router
from .domain.files.files_controller import file_router
from .domain.log.log_controller import log_router
from .domain.message.message_controller import message_router
from .domain.shared_chat.shared_chat_controller import shared_chat_router
from .domain.summary.summary_controller import summary_router
from .domain.user.user_controller import  user_router

from fastapi.middleware.cors import CORSMiddleware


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

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["*"] to allow all (not recommended in production)
    allow_credentials=True,
    allow_methods=["*"],  # GET, POST, etc.
    allow_headers=["*"],  # allow custom headers like Authorization
)


# Command to run the server:
# uvicorn app.main:app --reload

app.include_router(user_router, prefix="/api")

app.include_router(message_router, prefix="/api")

app.include_router(chat_router, prefix="/api")

app.include_router(file_router, prefix="/api")

app.include_router(summary_router, prefix="/api")

app.include_router(log_router, prefix="/api")

app.include_router(shared_chat_router, prefix="/api")

app.include_router(favorite_chat_router, prefix="/api")

app.include_router(admin_router, prefix="/api")
@app.get("/")
def hello_world():
    return "<p>Hello, World!</p>"