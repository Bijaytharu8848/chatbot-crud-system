from fastapi import FastAPI
from . import models
from .dbconnect import engine
from .blog import blog
from .chatbot import chat

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

app.include_router(blog.router)
app.include_router(chat.router)





