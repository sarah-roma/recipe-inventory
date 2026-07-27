from pydantic import BaseModel
from typing import Optional, List

# Recipe schemas
class RecipeCreate(BaseModel):
    recipeName: str
    bookID: int
    pageNumber: int
    categoryID: int
    ingredients: Optional[List[int]] = None
    flavours: Optional[List[int]] = None
    difficulty: str  # easy, medium, hard
    time: str  # short, medium, long
    madeBefore: bool = False
    status: Optional[str] = None  # favourite, staple, want to make
    tags: Optional[List[int]] = None
    notes: Optional[str] = None

class RecipeUpdate(BaseModel):
    recipeName: Optional[str] = None
    bookID: Optional[int] = None
    pageNumber: Optional[int] = None
    categoryID: Optional[int] = None
    ingredients: Optional[List[int]] = None
    flavours: Optional[List[int]] = None
    difficulty: Optional[str] = None
    time: Optional[str] = None
    madeBefore: Optional[bool] = None
    status: Optional[str] = None
    tags: Optional[List[int]] = None
    notes: Optional[str] = None

class RecipeSearch(BaseModel):
    recipeName: Optional[str] = None
    bookName: Optional[str] = None
    bookAuthor: Optional[str] = None
    categoryName: Optional[str] = None
    ingredientIDs: Optional[List[int]] = None
    excludeIngredientIDs: Optional[List[int]] = None
    flavourIDs: Optional[List[int]] = None
    excludeFlavourIDs: Optional[List[int]] = None
    difficulty: Optional[str] = None
    time: Optional[str] = None
    madeBefore: Optional[bool] = None
    status: Optional[str] = None

class Tag(BaseModel):
    tagID: int
    tagName: str

    class Config:
        from_attributes = True

# Ingredient schemas
class IngredientCreate(BaseModel):
    ingredientName: str

class Ingredient(IngredientCreate):
    ingredientID: int

    class Config:
        from_attributes = True

# Flavour schemas
class FlavourCreate(BaseModel):
    flavourName: str

class Flavour(FlavourCreate):
    flavourID: int

    class Config:
        from_attributes = True

# Book schemas
class BookCreate(BaseModel):
    bookName: str
    bookAuthor: str

class Book(BookCreate):
    bookID: int

    class Config:
        from_attributes = True

# Category schemas
class CategoryCreate(BaseModel):
    categoryName: str

class Category(CategoryCreate):
    categoryID: int

    class Config:
        from_attributes = True

class Recipe(BaseModel):
    recipeID: int
    recipeName: str
    bookID: int
    pageNumber: int
    categoryID: int
    difficulty: str  # easy, medium, hard
    time: str  # short, medium, long
    madeBefore: bool = False
    status: Optional[str] = None  # favourite, staple, want to make
    book: Book
    category: Category
    tags: list[Tag] = []
    ingredients: list[Ingredient] = []
    flavours: list[Flavour] = []
    notes: Optional[str] = None

    class Config:
        from_attributes = True
