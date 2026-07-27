from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Book, Category, Recipe, Ingredient, Flavour, Tag, recipe_ingredients, recipe_flavours
from schemas import BookCreate, CategoryCreate, RecipeCreate, RecipeUpdate, IngredientCreate, FlavourCreate, RecipeSearch

# Book operations
def create_book(db: Session, book: BookCreate):
    name = book.bookName.strip()
    author = book.bookAuthor.strip()
    if not name:
        raise ValueError("bookName cannot be empty")
    # avoid duplicate book by name+author (case-insensitive)
    existing = db.query(Book).filter(func.lower(Book.bookName) == name.lower(), func.lower(Book.bookAuthor) == author.lower()).first()
    if existing:
        return existing
    db_book = Book(bookName=name, bookAuthor=author)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def get_books(db: Session):
    return db.query(Book).all()

# Category operations
def create_category(db: Session, category: CategoryCreate):
    name = category.categoryName.strip()
    if not name:
        raise ValueError("categoryName cannot be empty")
    existing = db.query(Category).filter(func.lower(Category.categoryName) == name.lower()).first()
    if existing:
        return existing
    db_category = Category(categoryName=name)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def get_categories(db: Session):
    return db.query(Category).all()

# Recipe operations
def create_recipe(db: Session, recipe: RecipeCreate):
    data = recipe.model_dump()
    data['recipeName'] = data['recipeName'].strip()
    if not data['recipeName']:
        raise ValueError("recipeName cannot be empty")

    existing_recipe = db.query(Recipe).filter(
        func.lower(Recipe.recipeName) == data['recipeName'].lower(),
        Recipe.bookID == data['bookID'],
        Recipe.pageNumber == data['pageNumber']
    ).first()
    if existing_recipe:
        return existing_recipe

    # extract relations
    ingredient_ids = data.pop('ingredients', []) or []
    flavour_ids = data.pop('flavours', []) or []
    tag_ids = data.pop('tags', []) or []
    # validate related IDs exist
    missing_ings = []
    for ing_id in ingredient_ids:
        if not db.query(Ingredient).filter(Ingredient.ingredientID == ing_id).first():
            missing_ings.append(ing_id)

    missing_flavours = []
    for fl_id in flavour_ids:
        if not db.query(Flavour).filter(Flavour.flavourID == fl_id).first():
            missing_flavours.append(fl_id)

    missing_tags = []
    for tag_id in tag_ids:
        if not db.query(Tag).filter(Tag.tagID == tag_id).first():
            missing_tags.append(tag_id)

    if missing_ings or missing_flavours or missing_tags:
        msgs = []
        if missing_ings:
            msgs.append(f"missing ingredient IDs: {missing_ings}")
        if missing_flavours:
            msgs.append(f"missing flavour IDs: {missing_flavours}")
        if missing_tags:
            msgs.append(f"missing tag IDs: {missing_tags}")
        raise ValueError("; ".join(msgs))

    db_recipe = Recipe(**data)
    db.add(db_recipe)

    # attach ingredients
    for ing_id in ingredient_ids:
        ing = db.query(Ingredient).filter(Ingredient.ingredientID == ing_id).first()
        db_recipe.ingredients.append(ing)

    # attach flavours
    for fl_id in flavour_ids:
        fl = db.query(Flavour).filter(Flavour.flavourID == fl_id).first()
        db_recipe.flavours.append(fl)

    # attach tags
    for tag_id in tag_ids:
        tag = db.query(Tag).filter(Tag.tagID == tag_id).first()
        db_recipe.tags.append(tag)

    db.commit()
    db.refresh(db_recipe)
    return db_recipe

def search_recipes(db: Session, query: str = ""):
    """Search recipes by name"""
    if not query:
        return db.query(Recipe).all()
    return db.query(Recipe).filter(Recipe.recipeName.ilike(f"%{query}%")).all()


def filter_recipes(db: Session, filters: RecipeSearch):
    q = db.query(Recipe)

    if filters.recipeName:
        q = q.filter(Recipe.recipeName.ilike(f"%{filters.recipeName}%"))

    if filters.bookName:
        q = q.join(Recipe.book).filter(Book.bookName.ilike(f"%{filters.bookName}%"))

    if filters.bookAuthor:
        q = q.join(Recipe.book).filter(Book.bookAuthor.ilike(f"%{filters.bookAuthor}%"))

    if filters.categoryName:
        q = q.join(Recipe.category).filter(Category.categoryName.ilike(f"%{filters.categoryName}%"))

    if filters.difficulty:
        q = q.filter(Recipe.difficulty == filters.difficulty)

    if filters.time:
        q = q.filter(Recipe.time == filters.time)

    if filters.status:
        q = q.filter(Recipe.status == filters.status)

    if filters.madeBefore is not None:
        q = q.filter(Recipe.madeBefore == filters.madeBefore)

    if filters.ingredientIDs:
        q = q.join(Recipe.ingredients).filter(Ingredient.ingredientID.in_(filters.ingredientIDs))

    if filters.excludeIngredientIDs:
        excluded = db.query(recipe_ingredients.c.recipeID).filter(recipe_ingredients.c.ingredientID.in_(filters.excludeIngredientIDs)).subquery()
        q = q.filter(~Recipe.recipeID.in_(excluded))

    if filters.flavourIDs:
        q = q.join(Recipe.flavours).filter(Flavour.flavourID.in_(filters.flavourIDs))

    if filters.excludeFlavourIDs:
        excluded = db.query(recipe_flavours.c.recipeID).filter(recipe_flavours.c.flavourID.in_(filters.excludeFlavourIDs)).subquery()
        q = q.filter(~Recipe.recipeID.in_(excluded))

    return q.distinct().order_by(Recipe.recipeName).all()


def get_recipe(db: Session, recipe_id: int):
    return db.query(Recipe).filter(Recipe.recipeID == recipe_id).first()


def update_recipe(db: Session, recipe_id: int, recipe_update: RecipeUpdate):
    recipe = get_recipe(db, recipe_id)
    if not recipe:
        raise ValueError("recipe not found")
    
    data = recipe_update.model_dump(exclude_unset=True)
    
    # extract relations
    ingredient_ids = data.pop('ingredients', None)
    flavour_ids = data.pop('flavours', None)
    tag_ids = data.pop('tags', None)
    
    # validate related IDs exist
    if ingredient_ids is not None:
        missing_ings = []
        for ing_id in ingredient_ids:
            if not db.query(Ingredient).filter(Ingredient.ingredientID == ing_id).first():
                missing_ings.append(ing_id)
        if missing_ings:
            raise ValueError(f"missing ingredient IDs: {missing_ings}")
    
    if flavour_ids is not None:
        missing_flavours = []
        for fl_id in flavour_ids:
            if not db.query(Flavour).filter(Flavour.flavourID == fl_id).first():
                missing_flavours.append(fl_id)
        if missing_flavours:
            raise ValueError(f"missing flavour IDs: {missing_flavours}")
    
    if tag_ids is not None:
        missing_tags = []
        for tag_id in tag_ids:
            if not db.query(Tag).filter(Tag.tagID == tag_id).first():
                missing_tags.append(tag_id)
        if missing_tags:
            raise ValueError(f"missing tag IDs: {missing_tags}")
    
    # update scalar fields
    for key, value in data.items():
        if hasattr(recipe, key):
            setattr(recipe, key, value)
    
    # update relationships
    if ingredient_ids is not None:
        recipe.ingredients.clear()
        for ing_id in ingredient_ids:
            ing = db.query(Ingredient).filter(Ingredient.ingredientID == ing_id).first()
            recipe.ingredients.append(ing)
    
    if flavour_ids is not None:
        recipe.flavours.clear()
        for fl_id in flavour_ids:
            fl = db.query(Flavour).filter(Flavour.flavourID == fl_id).first()
            recipe.flavours.append(fl)
    
    if tag_ids is not None:
        recipe.tags.clear()
        for tag_id in tag_ids:
            tag = db.query(Tag).filter(Tag.tagID == tag_id).first()
            recipe.tags.append(tag)
    
    db.commit()
    db.refresh(recipe)
    return recipe


def delete_recipe(db: Session, recipe_id: int):
    recipe = get_recipe(db, recipe_id)
    if not recipe:
        raise ValueError("recipe not found")
    db.delete(recipe)
    db.commit()
    return recipe

# Ingredient operations
def create_ingredient(db: Session, ingredient: IngredientCreate):
    name = ingredient.ingredientName.strip()
    if not name:
        raise ValueError("ingredientName cannot be empty")
    existing = db.query(Ingredient).filter(func.lower(Ingredient.ingredientName) == name.lower()).first()
    if existing:
        return existing
    db_ingredient = Ingredient(ingredientName=name)
    db.add(db_ingredient)
    db.commit()
    db.refresh(db_ingredient)
    return db_ingredient

# Flavour operations
def create_flavour(db: Session, flavour: FlavourCreate):
    name = flavour.flavourName.strip()
    if not name:
        raise ValueError("flavourName cannot be empty")
    existing = db.query(Flavour).filter(func.lower(Flavour.flavourName) == name.lower()).first()
    if existing:
        return existing
    db_flavour = Flavour(flavourName=name)
    db.add(db_flavour)
    db.commit()
    db.refresh(db_flavour)
    return db_flavour

def get_ingredients(db: Session):
    return db.query(Ingredient).order_by(Ingredient.ingredientName).all()

def get_flavours(db: Session):
    return db.query(Flavour).order_by(Flavour.flavourName).all()