"""
Database initialization script
Run this script to create all tables in the database
"""

import os
from database import engine, DATABASE_URL
from models import Base
from sqlalchemy import inspect

def init_db():
    """Create all tables in the database"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    
    # Check that database was created
    db_path = DATABASE_URL.replace('sqlite:///', '')
    if os.path.exists(db_path):
        print(f"Database file created: {db_path}")
    else:
        print(f"Error: Database file not created at {db_path}")
        return False
    
    # Check that tables exist
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    expected_tables = ['books', 'categories', 'flavours', 'ingredients', 'tags', 'recipes', 'recipe_ingredients', 'recipe_flavours', 'recipe_tags']
    
    missing = [t for t in expected_tables if t not in tables]
    if missing:
        print(f"Error: Missing tables: {missing}")
        return False
    
    print(f"All {len(expected_tables)} tables created successfully")
    return True


if __name__ == "__main__":
    init_db()
