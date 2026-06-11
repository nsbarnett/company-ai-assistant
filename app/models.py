# Existing tables
# Database

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database import Base

# Create users table
class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(String)

    role = Column(String)

    communication_style = Column(String)