from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import os

# Database URL - uses SQLite for simplicity
DATABASE_URL = "sqlite:///./recipes.db"

# Create engine
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}  # Needed for SQLite
)

# Create session factory
SessionLocal = sessionmaker(
    autocommit=False, 
    autoflush=False, 
    bind=engine
)


def get_db():
    """Dependency for getting database sessions in FastAPI"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
