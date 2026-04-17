DROP TABLE IF EXISTS products;

CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_name TEXT NOT NULL,
    quantity REAL NOT NULL,
    unit TEXT NOT NULL CHECK (unit IN ('kg', 'gram', 'liter', 'ml', 'piece')),
    price REAL NOT NULL CHECK (price >= 0),
    pfand REAL NOT NULL DEFAULT 0 CHECK (pfand >= 0)
);

CREATE INDEX idx_products_name ON products (product_name COLLATE NOCASE);
