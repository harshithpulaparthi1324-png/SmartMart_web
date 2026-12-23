from flask import Flask, jsonify, request
from pathlib import Path
from contextlib import closing
import math
import sqlite3

app = Flask(__name__)
DB = Path(__file__).with_name("smartmart_catalog.db")

SEED = [{'category': 'Mobiles',
  'color': '#DDD6FE',
  'details': '8GB RAM | 50MP Camera | 5000mAh Battery',
  'interest': 'Camera',
  'name': 'Nova Smartphone',
  'price': 17999,
  'rating': 4.8,
  'type': 'phone'},
 {'category': 'Laptops',
  'color': '#BFDBFE',
  'details': '16GB RAM | 512GB SSD | Full HD Display',
  'interest': 'Study',
  'name': 'Pro Laptop',
  'price': 42999,
  'rating': 4.7,
  'type': 'laptop'},
 {'category': 'Audio',
  'color': '#A7F3D0',
  'details': 'Bluetooth | Noise Cancellation | 35H Battery',
  'interest': 'Music',
  'name': 'Wireless Headphones',
  'price': 2999,
  'rating': 4.9,
  'type': 'headphones'},
 {'category': 'Wearables',
  'color': '#FED7AA',
  'details': 'Heart Rate Monitor | Fitness Tracking',
  'interest': 'Fitness',
  'name': 'Smart Watch',
  'price': 3499,
  'rating': 4.6,
  'type': 'watch'},
 {'category': 'Accessories',
  'color': '#FBCFE8',
  'details': 'RGB Lighting | Mechanical Keys | USB',
  'interest': 'Gaming',
  'name': 'Gaming Keyboard',
  'price': 1999,
  'rating': 4.5,
  'type': 'keyboard'},
 {'category': 'Mobiles',
  'color': '#A5F3FC',
  'details': '108MP Camera | 12GB RAM | 6000mAh Battery',
  'interest': 'Camera',
  'name': 'Camera Phone',
  'price': 22999,
  'rating': 4.9,
  'type': 'phone'}]


def connect():
    db = sqlite3.connect(DB)
    db.row_factory = sqlite3.Row
    return db


def initialize():
    with closing(connect()) as db, db:
        db.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                price INTEGER NOT NULL,
                category TEXT NOT NULL,
                rating REAL NOT NULL,
                details TEXT NOT NULL,
                color TEXT NOT NULL,
                type TEXT NOT NULL,
                interest TEXT NOT NULL
            )
        """)
        for i, p in enumerate(SEED, 1):
            db.execute(
                """INSERT OR IGNORE INTO products
                (id, name, price, category, rating, details, color, type, interest)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (i, p["name"], p["price"], p["category"], p["rating"],
                 p["details"], p["color"], p["type"], p["interest"])
            )


@app.get("/products")
def recommend():
    search = request.args.get("search", "").strip().lower()
    category = request.args.get("category", "All")
    interest = request.args.get("interest", "All").lower()
    raw_budget = request.args.get("budget", "").strip()
    try:
        budget = float(raw_budget) if raw_budget else math.inf
        if budget < 0 or (raw_budget and not math.isfinite(budget)):
            raise ValueError
    except ValueError:
        return jsonify(error="Enter a valid nonnegative budget."), 400

    with closing(connect()) as db:
        rows = db.execute("SELECT * FROM products").fetchall()

    results = []
    for row in rows:
        p = dict(row)
        text = " ".join(p[k] for k in ("name", "category", "details", "interest")).lower()
        if search not in text or p["price"] > budget:
            continue
        if category != "All" and p["category"] != category:
            continue
        p["score"] = p["rating"] + (5 if p["interest"].lower() == interest else 0)
        results.append(p)
    results.sort(key=lambda p: p["score"], reverse=True)
    return jsonify(results)


if __name__ == "__main__":
    initialize()
    app.run(host="127.0.0.1", port=5000)
