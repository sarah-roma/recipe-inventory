-- SQLite schema for the current recipe inventory application

CREATE TABLE books (
    bookID INTEGER PRIMARY KEY AUTOINCREMENT,
    bookName TEXT NOT NULL,
    bookAuthor TEXT NOT NULL
);

CREATE TABLE categories (
    categoryID INTEGER PRIMARY KEY AUTOINCREMENT,
    categoryName TEXT NOT NULL UNIQUE
);

CREATE TABLE flavours (
    flavourID INTEGER PRIMARY KEY AUTOINCREMENT,
    flavourName TEXT NOT NULL UNIQUE
);

CREATE TABLE ingredients (
    ingredientID INTEGER PRIMARY KEY AUTOINCREMENT,
    ingredientName TEXT NOT NULL UNIQUE
);

CREATE TABLE tags (
    tagID INTEGER PRIMARY KEY AUTOINCREMENT,
    tagName TEXT NOT NULL UNIQUE
);

CREATE TABLE recipes (
    recipeID INTEGER PRIMARY KEY AUTOINCREMENT,
    recipeName TEXT NOT NULL,
    bookID INTEGER NOT NULL,
    pageNumber INTEGER NOT NULL,
    categoryID INTEGER NOT NULL,
    difficulty TEXT NOT NULL CHECK(difficulty IN ('easy','medium','hard')),
    time TEXT NOT NULL CHECK(time IN ('short','medium','long')),
    madeBefore INTEGER NOT NULL DEFAULT 0,
    status TEXT CHECK(status IN ('favourite','staple','want to make')),
    notes TEXT,
    FOREIGN KEY(bookID) REFERENCES books(bookID),
    FOREIGN KEY(categoryID) REFERENCES categories(categoryID)
);

CREATE TABLE recipe_ingredients (
    recipeID INTEGER NOT NULL,
    ingredientID INTEGER NOT NULL,
    PRIMARY KEY (recipeID, ingredientID),
    FOREIGN KEY(recipeID) REFERENCES recipes(recipeID) ON DELETE CASCADE,
    FOREIGN KEY(ingredientID) REFERENCES ingredients(ingredientID) ON DELETE CASCADE
);

CREATE TABLE recipe_flavours (
    recipeID INTEGER NOT NULL,
    flavourID INTEGER NOT NULL,
    PRIMARY KEY (recipeID, flavourID),
    FOREIGN KEY(recipeID) REFERENCES recipes(recipeID) ON DELETE CASCADE,
    FOREIGN KEY(flavourID) REFERENCES flavours(flavourID) ON DELETE CASCADE
);

CREATE TABLE recipe_tags (
    recipeID INTEGER NOT NULL,
    tagID INTEGER NOT NULL,
    PRIMARY KEY (recipeID, tagID),
    FOREIGN KEY(recipeID) REFERENCES recipes(recipeID) ON DELETE CASCADE,
    FOREIGN KEY(tagID) REFERENCES tags(tagID) ON DELETE CASCADE
);

-- Sample seed data
INSERT INTO books (bookName, bookAuthor) VALUES
    ('how to bake', 'paul hollywood');

INSERT INTO categories (categoryName) VALUES
    ('cake'),
    ('pastry'),
    ('pies and tarts'),
    ('cookies and biscuits'),
    ('cupcakes and muffins'),
    ('traybakes'),
    ('brownies'),
    ('bread'),
    ('puddings'),
    ('savoury'),
    ('other');

INSERT INTO ingredients (ingredientName) VALUES
    ('flour'),
    ('eggs'),
    ('butter'),
    ('sugar'),
    ('banana'),
    ('lemon'),
    ('biscoff'),
    ('cocoa powder'),
    ('chocolate'),
    ('vanilla'),
    ('yeast'),
    ('oil'),
    ('cornflour'),
    ('baking powder'),
    ('bicarbonate of soda'),
    ('cinnamon'),
    ('ginger'),
    ('fruit'),
    ('milk'),
    ('cream');

INSERT INTO flavours (flavourName) VALUES
    ('chocolate'),
    ('vanilla'),
    ('caramel'),
    ('lemon'),
    ('fruit'),
    ('savory'),
    ('other');
