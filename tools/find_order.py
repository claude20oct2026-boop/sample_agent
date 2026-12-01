"""Find an order by ID in data/sample.db.

Usage: python tools/find_order.py <order_id>

Prints the order as JSON, including its customer and product.
Exit codes: 0 = found, 1 = no such order, 2 = bad input or database error.
"""
import argparse
import json
import sqlite3
import sys
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "sample.db"

QUERY = """
SELECT o.id, o.order_date, o.quantity,
       c.id AS customer_id, c.name AS customer_name, c.email, c.city,
       p.id AS product_id, p.name AS product_name, p.category, p.price
FROM orders o
LEFT JOIN customers c ON c.id = o.customer_id
LEFT JOIN products p ON p.id = o.product_id
WHERE o.id = ?
"""


def find_order(order_id, db_path=DB_PATH):
    """Return the order as a dict, or None if it does not exist."""
    # Read-only mode: never changes the data, never creates a missing database.
    con = sqlite3.connect(f"{Path(db_path).as_uri()}?mode=ro", uri=True)
    try:
        con.row_factory = sqlite3.Row
        row = con.execute(QUERY, (order_id,)).fetchone()
    finally:
        con.close()
    if row is None:
        return None
    total = None if row["price"] is None else round(row["price"] * row["quantity"], 2)
    return {
        "order_id": row["id"],
        "order_date": row["order_date"],
        "quantity": row["quantity"],
        "total_at_current_price": total,
        "customer": {
            "id": row["customer_id"],
            "name": row["customer_name"],
            "email": row["email"],
            "city": row["city"],
        },
        "product": {
            "id": row["product_id"],
            "name": row["product_name"],
            "category": row["category"],
            "price": row["price"],
        },
    }


def main():
    parser = argparse.ArgumentParser(description="Find an order by ID.")
    parser.add_argument("order_id", type=int, help="numeric order ID")
    args = parser.parse_args()  # exits with code 2 if the ID is not a number

    try:
        order = find_order(args.order_id)
    except (sqlite3.Error, OverflowError) as e:
        print(f"Error reading {DB_PATH}: {e}", file=sys.stderr)
        return 2

    if order is None:
        print(f"Order {args.order_id} not found.", file=sys.stderr)
        return 1

    print(json.dumps(order, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
