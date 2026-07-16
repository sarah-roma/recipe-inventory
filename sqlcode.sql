CREATE DATABASE database_name; 

CREATE TABLE books (
    bookID INT AUTO_INCREMENT PRIMARY KEY,
    bookName VARCHAR(255) NOT NULL,
    bookAuthor VARCHAR(255) NOT NULL
);

CREATE TABLE categories (
    categoryID INT AUTO_INCREMENT PRIMARY KEY,
    categoryName VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE flavours (
    flavourID INT AUTO_INCREMENT PRIMARY KEY,
    flavourName VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE ingredients (
    ingredientID INT AUTO_INCREMENT PRIMARY KEY,
    ingredientName VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE recipes (
    recipeID INT AUTO_INCREMENT PRIMARY KEY,

    recipeName VARCHAR(255) NOT NULL,

    bookID INT NOT NULL,
    pageNumber INT NOT NULL,

    categoryID INT NOT NULL,

    difficulty ENUM('easy', 'medium', 'hard') NOT NULL,

    time ENUM('short', 'medium', 'long') NOT NULL,

    madeBefore BOOLEAN NOT NULL DEFAULT FALSE,

    status ENUM('favourite', 'staple', 'want to make') NULL,

    notes TEXT NULL,

    CONSTRAINT fk_recipe_book
        FOREIGN KEY (bookID)
        REFERENCES books(bookID),

    CONSTRAINT fk_recipe_category
        FOREIGN KEY (categoryID)
        REFERENCES categories(categoryID)
);

CREATE TABLE recipe_ingredients (
    recipeID INT NOT NULL,
    ingredientID INT NOT NULL,

    PRIMARY KEY (recipeID, ingredientID),

    CONSTRAINT fk_ri_recipe
        FOREIGN KEY (recipeID)
        REFERENCES recipes(recipeID)
        ON DELETE CASCADE,

    CONSTRAINT fk_ri_ingredient
        FOREIGN KEY (ingredientID)
        REFERENCES ingredients(ingredientID)
        ON DELETE CASCADE
);

CREATE TABLE recipe_flavours (
    recipeID INT NOT NULL,
    flavourID INT NOT NULL,

    PRIMARY KEY (recipeID, flavourID),

    CONSTRAINT fk_rf_recipe
        FOREIGN KEY (recipeID)
        REFERENCES recipes(recipeID)
        ON DELETE CASCADE,

    CONSTRAINT fk_rf_flavour
        FOREIGN KEY (flavourID)
        REFERENCES flavours(flavourID)
        ON DELETE CASCADE
);

CREATE TABLE recipe_tags (
    recipeID INT NOT NULL,
    tagID INT NOT NULL,

    PRIMARY KEY (recipeID, tagID),

    CONSTRAINT fk_rt_recipe
        FOREIGN KEY (recipeID)
        REFERENCES recipes(recipeID)
        ON DELETE CASCADE,

    CONSTRAINT fk_rt_tag
        FOREIGN KEY (tagID)
        REFERENCES tags(tagID)
        ON DELETE CASCADE
);