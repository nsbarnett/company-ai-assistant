# How we connect to database

# Database Connection Factory
from sqlalchemy import create_engine

#Conversation with database
from sqlalchemy.orm import sessionmaker

# Parent class for all tables
from sqlalchemy.orm import declarative_base

DATABASE_URL = "sqlite:///users.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()