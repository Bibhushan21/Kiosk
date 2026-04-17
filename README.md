# Shop Price Search (Flask + SQLite)

A fast, modern product price search app for personal shop use.

## Features

- Modern landing page UI
- Real-time prefix search (`A` -> all A products, `AP` -> AP products)
- Product list output (not chatbot UI)
- SQLite database with fields:
  - `product_name`
  - `quantity`
  - `unit` (`kg`, `gram`, `liter`, `ml`, `piece`)
  - `price`

## Setup

1. Install dependencies:

   ```bash
   python -m pip install -r requirements.txt
   ```

2. Create database and seed sample products:

   ```bash
   python init_db.py
   ```

3. Start app:

   ```bash
   python app.py
   ```

4. Open:

   [http://127.0.0.1:5000](http://127.0.0.1:5000)

## Add your own products

Edit the `SEED_PRODUCTS` list in `init_db.py`, then run:

```bash
python init_db.py
```

This recreates the database file (`shop.db`) with your updated products.
