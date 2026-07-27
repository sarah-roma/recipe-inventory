from fastapi import FastAPI, Depends, HTTPException, Path
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from database import get_db, engine
from models import Base
import crud
import schemas

# Create tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Recipe Inventory API", version="1.0.0")


@app.get("/recipe-form", response_class=HTMLResponse)
def recipe_form():
    with open("templates/recipe_form.html", "r", encoding="utf-8") as f:
        return f.read()


# Search endpoint
@app.get("/search", response_model=list[schemas.Recipe])
def search_recipes(query: str = "", db: Session = Depends(get_db)):
    """
    Search recipes by name
    
    - **query**: Search term (searches recipe names)
    """
    return crud.search_recipes(db, query)


@app.get("/recipes/{recipe_id}", response_model=schemas.Recipe)
def get_recipe(recipe_id: int, db: Session = Depends(get_db)):
    """Get a recipe by ID."""
    recipe = crud.get_recipe(db, recipe_id)
    if not recipe:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe


@app.post("/search", response_model=list[schemas.Recipe])
def filter_recipes(filters: schemas.RecipeSearch, db: Session = Depends(get_db)):
    """
    Search recipes by multiple fields.
    """
    return crud.filter_recipes(db, filters)


# Add recipe endpoint
@app.post("/recipes", response_model=schemas.Recipe)
def add_recipe(recipe: schemas.RecipeCreate, db: Session = Depends(get_db)):
    """
    Add a new recipe to the database
    
    - **recipeName**: Name of the recipe
    - **bookID**: ID of the source book
    - **pageNumber**: Page number in the book
    - **categoryID**: Category ID
    - **difficulty**: easy, medium, or hard
    - **time**: short, medium, or long
    - **madeBefore**: Whether you've made this recipe before
    - **status**: favourite, staple, or want to make (optional)
    - **notes**: Any notes about the recipe (optional)
    """
    try:
        return crud.create_recipe(db, recipe)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.put("/recipes/{recipe_id}", response_model=schemas.Recipe)
def update_recipe(recipe_id: int = Path(...), recipe_update: schemas.RecipeUpdate = None, db: Session = Depends(get_db)):
    """Update a recipe. Only provided fields will be updated."""
    try:
        return crud.update_recipe(db, recipe_id, recipe_update)
    except ValueError as e:
        raise HTTPException(status_code=404 if "not found" in str(e) else 400, detail=str(e))


@app.delete("/recipes/{recipe_id}")
def remove_recipe(recipe_id: int, db: Session = Depends(get_db)):
    """Delete a recipe by ID."""
    try:
        crud.delete_recipe(db, recipe_id)
        return {"detail": f"Recipe {recipe_id} deleted."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


# Book management endpoints
@app.post("/books", response_model=schemas.Book)
def add_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    """Add a new book to the database"""
    try:
        return crud.create_book(db, book)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/books", response_model=list[schemas.Book])
def get_books(db: Session = Depends(get_db)):
    """Get all books"""
    return crud.get_books(db)


# Category management endpoints
@app.post("/categories", response_model=schemas.Category)
def add_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    """Add a new category to the database"""
    try:
        return crud.create_category(db, category)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/categories", response_model=list[schemas.Category])
def get_categories(db: Session = Depends(get_db)):
    """Get all categories"""
    return crud.get_categories(db)


# Flavour management endpoints
@app.post("/flavours", response_model=schemas.Flavour)
def add_flavour(flavour: schemas.FlavourCreate, db: Session = Depends(get_db)):
    """Add a new flavour to the database"""
    try:
        return crud.create_flavour(db, flavour)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/flavours", response_model=list[schemas.Flavour])
def get_flavours(db: Session = Depends(get_db)):
    """Get all flavours"""
    return crud.get_flavours(db)


# Ingredient management endpoints
@app.post("/ingredients", response_model=schemas.Ingredient)
def add_ingredient(ingredient: schemas.IngredientCreate, db: Session = Depends(get_db)):
    """Add a new ingredient to the database"""
    try:
        return crud.create_ingredient(db, ingredient)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/ingredients", response_model=list[schemas.Ingredient])
def get_ingredients(db: Session = Depends(get_db)):
    """Get all ingredients"""
    return crud.get_ingredients(db)