from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

# SessionLocal creates database sessions
# engine manages the database connection
from app.database import SessionLocal, engine

# Base contains metadata about all tables
# User is the SQLAlchemy model representing the users table
from app.models import Base, User

# UserCreate defines the JSON structure expected by the API
from app.schemas import UserCreate
from app.schemas import UserCreate, ChatRequest

# Create FastAPI application instance
app = FastAPI()

# Create all tables defined in models.py
# If the users table doesn't exist, SQLAlchemy will create it
Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"message": "Company AI Assistant API is running"}


def get_db():
    """
    Creates a database session for a request.

    FastAPI uses this function as a dependency.

    Flow:
        Request arrives
            ↓
        SessionLocal() creates database session
            ↓
        Session passed to endpoint
            ↓
        Endpoint finishes
            ↓
        Session closed
    """

    # Open database session
    db = SessionLocal()

    try:
        # Give session to FastAPI endpoint
        yield db

    finally:
        # Always close session when request completes
        db.close()


@app.post("/users")
def create_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):
    """
    Creates a new user.

    Example request:

    POST /users

    {
        "name": "Naim",
        "role": "Engineer",
        "communication_style": "concise"
    }

    FastAPI automatically:
        1. Validates JSON using UserCreate schema
        2. Calls get_db()
        3. Injects database session into 'db'
    """

    # Create SQLAlchemy User object in memory
    # This object is NOT in the database yet
    new_user = User(
        name=user.name,
        role=user.role,
        communication_style=user.communication_style
    )

    # Tell SQLAlchemy to track this object
    # Still not saved to database
    db.add(new_user)

    # Execute INSERT statement and save record
    db.commit()

    # Reload object from database
    # Useful for retrieving generated fields such as id
    db.refresh(new_user)

    # Convert User object into JSON response
    return new_user

@app.post("/chat")
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == request.user_id).first()

    if user is None:
        return {"error": "User not found"}
    
    style_instruction = f"Respond in a {user.communication_style} style."

    fake_response = f"{style_instruction} You asked: {request.message}"

    return {
        "user": user.name,
        "communication_style": user.communication_style,
        "response": fake_response
    }