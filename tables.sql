CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT
);

CREATE TABLE recipes (
    id INTEGER PRIMARY KEY,
    author_id INTEGER REFERENCES users (id),
    title TEXT,
    description TEXT,
    notes TEXT
);

CREATE TABLE ingredients (
    id INTEGER PRIMARY KEY,
    name TEXT
);

CREATE TABLE recipe_ingredients (
    ingredient_id INTEGER REFERENCES ingredients (id),
    recipe_id INTEGER REFERENCES recipes (id),
    PRIMARY KEY (ingredient_id, recipe_id)
);

CREATE TABLE instructions (
    id INTEGER PRIMARY KEY,
    recipe_id INTEGER REFERENCES recipes (id),
    step_number INTEGER,
    instruction TEXT
);

CREATE TABLE ingredient_aliases (
    id INTEGER PRIMARY KEY,
    ingredient_id INTEGER REFERENCES ingredients (id),
    alias TEXT
);
