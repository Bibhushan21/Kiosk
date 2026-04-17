import sqlite3
from pathlib import Path

from flask import Flask, jsonify, render_template, request


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "shop.db"

app = Flask(__name__)


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/search")
def search_products():
    query = request.args.get("q", "").strip()
    limit = min(max(request.args.get("limit", default=20, type=int), 1), 100)

    with get_connection() as connection:
        if query:
            rows = connection.execute(
                """
                SELECT
                    id,
                    product_name,
                    quantity,
                    unit,
                    price,
                    pfand,
                    (price + pfand) AS total_price
                FROM products
                WHERE product_name LIKE ? COLLATE NOCASE
                ORDER BY product_name ASC
                LIMIT ?
                """,
                (f"{query}%", limit),
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT
                    id,
                    product_name,
                    quantity,
                    unit,
                    price,
                    pfand,
                    (price + pfand) AS total_price
                FROM products
                ORDER BY product_name ASC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

    products = [dict(row) for row in rows]
    return jsonify({"products": products, "count": len(products)})


if __name__ == "__main__":
    app.run(debug=True)
