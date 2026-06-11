"""
SQLAlchemy = A Translator:

Python Objects
        ↓
SQLAlchemy
        ↓
SQL Database
"""
# What data API expects
# API Requests

# We define expected structure.

from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    role: str
    communication_style: str

class ChatRequest(BaseModel):
    user_id: int
    message: str