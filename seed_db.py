"""Seed the database with initial books, categories, ingredients, and flavours."""

from database import SessionLocal
from crud import create_book, create_category, create_ingredient, create_flavour
from schemas import BookCreate, CategoryCreate, IngredientCreate, FlavourCreate


def seed_database():
    db = SessionLocal()
    try:
        books = [
            {"bookName": "how to bake", "bookAuthor": "paul hollywood"},
        ]

        categories = [
            {"categoryName": "cake"},
            {"categoryName": "pastry"},
            {"categoryName": "pies and tarts"},
            {"categoryName": "cookies and biscuits"},
            {"categoryName": "cupcakes and muffins"},
            {"categoryName": "traybakes"},
            {"categoryName": "brownies"},
            {"categoryName": "bread"},
            {"categoryName": "puddings"},
            {"categoryName": "savoury"},
            {"categoryName": "other"},
        ]

        ingredients = [
            {"ingredientName": "flour"},
            {"ingredientName": "eggs"},
            {"ingredientName": "butter"},
            {"ingredientName": "sugar"},
            {"ingredientName": "banana"},
            {"ingredientName": "lemon"},
            {"ingredientName": "biscoff"},
            {"ingredientName": "cocoa powder"},
            {"ingredientName": "chocolate"},
            {"ingredientName": "vanilla"},
            {"ingredientName": "yeast"},
            {"ingredientName": "oil"},
            {"ingredientName": "cornflour"},
            {"ingredientName": "baking powder"},
            {"ingredientName": "bicarbonate of soda"},
            {"ingredientName": "cinnamon"},
            {"ingredientName": "ginger"},
            {"ingredientName": "fruit"},
            {"ingredientName": "milk"},
            {"ingredientName": "cream"},
        ]

        flavours = [
            {"flavourName": "chocolate"},
            {"flavourName": "vanilla"},
            {"flavourName": "caramel"},
            {"flavourName": "lemon"},
            {"flavourName": "fruit"},
            {"flavourName": "savory"},
            {"flavourName": "other"},
        ]

        print("Seeding books...")
        for book in books:
            create_book(db, BookCreate(**book))

        print("Seeding categories...")
        for category in categories:
            create_category(db, CategoryCreate(**category))

        print("Seeding ingredients...")
        for ingredient in ingredients:
            create_ingredient(db, IngredientCreate(**ingredient))

        print("Seeding flavours...")
        for flavour in flavours:
            create_flavour(db, FlavourCreate(**flavour))

        print("\nSeed complete.")
    except Exception as exc:
        db.rollback()
        print(f"Seeding failed: {exc}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
