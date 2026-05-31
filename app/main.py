# main.py
# Endpoints
"""
Run with uvicorn (the ASGI server)
Without uvicorn, app = FastAPI() just sits there. Nobody is listening for traffic.

FastAPI = restaurant kitchen

Uvicorn = waiter
--------------------------------------
Request:

http://localhost:8000
↓
arrives on
Port 8000
↓
Uvicorn receives it
↓
FastAPI processes it

"""

from fastapi import FastAPI
import os

from database import engine
from models import Base

# def main():
app = FastAPI()
api_key = os.getenv("OPENAI_API_KEY")

Base.metadata.create_all(
    bind=engine
)

@app.get("/")
def home():
    return {"message": "hello from docker"}



# if __name__ ==  "__main__":
#     main()