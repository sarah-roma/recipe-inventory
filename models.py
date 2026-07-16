from sqlalchemy import Column, Integer, String, Boolean, Enum, Text, ForeignKey, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

# Association tables for many-to-many relationships
recipe_ingredients = Table(
    'recipe_ingredients',
    Base.metadata,
    Column('recipeID', Integer, ForeignKey('recipes.recipeID', ondelete='CASCADE'), primary_key=True),
    Column('ingredientID', Integer, ForeignKey('ingredients.ingredientID', ondelete='CASCADE'), primary_key=True)
)

recipe_flavours = Table(
    'recipe_flavours',
    Base.metadata,
    Column('recipeID', Integer, ForeignKey('recipes.recipeID', ondelete='CASCADE'), primary_key=True),
    Column('flavourID', Integer, ForeignKey('flavours.flavourID', ondelete='CASCADE'), primary_key=True)
)

recipe_tags = Table(
    'recipe_tags',
    Base.metadata,
    Column('recipeID', Integer, ForeignKey('recipes.recipeID', ondelete='CASCADE'), primary_key=True),
    Column('tagID', Integer, ForeignKey('tags.tagID', ondelete='CASCADE'), primary_key=True)
)


class Book(Base):
    __tablename__ = 'books'
    
    bookID = Column(Integer, primary_key=True, autoincrement=True)
    bookName = Column(String(255), nullable=False)
    bookAuthor = Column(String(255), nullable=False)
    
    recipes = relationship('Recipe', back_populates='book')


class Category(Base):
    __tablename__ = 'categories'
    
    categoryID = Column(Integer, primary_key=True, autoincrement=True)
    categoryName = Column(String(100), nullable=False, unique=True)
    
    recipes = relationship('Recipe', back_populates='category')


class Flavour(Base):
    __tablename__ = 'flavours'
    
    flavourID = Column(Integer, primary_key=True, autoincrement=True)
    flavourName = Column(String(100), nullable=False, unique=True)


class Ingredient(Base):
    __tablename__ = 'ingredients'
    
    ingredientID = Column(Integer, primary_key=True, autoincrement=True)
    ingredientName = Column(String(100), nullable=False, unique=True)


class Tag(Base):
    __tablename__ = 'tags'
    
    tagID = Column(Integer, primary_key=True, autoincrement=True)
    tagName = Column(String(100), nullable=False, unique=True)


class Recipe(Base):
    __tablename__ = 'recipes'
    
    recipeID = Column(Integer, primary_key=True, autoincrement=True)
    recipeName = Column(String(255), nullable=False)
    bookID = Column(Integer, ForeignKey('books.bookID'), nullable=False)
    pageNumber = Column(Integer, nullable=False)
    categoryID = Column(Integer, ForeignKey('categories.categoryID'), nullable=False)
    difficulty = Column(Enum('easy', 'medium', 'hard'), nullable=False)
    time = Column(Enum('short', 'medium', 'long'), nullable=False)
    madeBefore = Column(Boolean, default=False, nullable=False)
    status = Column(Enum('favourite', 'staple', 'want to make'), nullable=True)
    notes = Column(Text, nullable=True)
    
    book = relationship('Book', back_populates='recipes')
    category = relationship('Category', back_populates='recipes')
    ingredients = relationship('Ingredient', secondary=recipe_ingredients)
    flavours = relationship('Flavour', secondary=recipe_flavours)
    tags = relationship('Tag', secondary=recipe_tags)
