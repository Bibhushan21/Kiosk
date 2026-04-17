import sqlite3
import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "shop.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"
CSV_PATH = BASE_DIR / "products.csv"


def normalize_unit(unit: str) -> str:
    """Map friendly unit aliases to DB-safe enum values."""
    alias = {
        "dozen": "piece",
        "pcs": "piece",
        "pc": "piece",
        "l": "liter",
        "g": "gram",
    }
    return alias.get(unit.lower(), unit.lower())


def initialize_database() -> None:
    with sqlite3.connect(DB_PATH) as connection:
        schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
        connection.executescript(schema_sql)

        prepared_rows = []
        with CSV_PATH.open("r", encoding="utf-8", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                name = row["product_name"].strip()
                quantity = float(row["quantity"])
                unit = normalize_unit(row["unit"])
                # In your current file, price is total shelf price.
                # We keep pfand separate and default it to 0 unless provided.
                price = float(row["price"])
                pfand = float(row.get("pfand", 0) or 0)

                prepared_rows.append((name, quantity, unit, price, pfand))

        if prepared_rows:
            connection.executemany(
                """
                INSERT INTO products (product_name, quantity, unit, price, pfand)
                VALUES (?, ?, ?, ?, ?)
                """,
                prepared_rows,
            )

        connection.commit()

    print(f"Database created at: {DB_PATH}")
    print(f"{len(prepared_rows)} products inserted successfully.")


if __name__ == "__main__":
    initialize_database()
