---
name: find-order
description: Look up an order by its ID with the tools/find_order.py script. Use whenever the user asks to find, show, or check an order, or asks about the customer, product, quantity, date, or total of a specific order number (e.g. "find order 42", "who placed order #7?").
---

# Find an order by ID

Always use `tools/find_order.py` to look up an order. Don't write your own SQL or ad-hoc script for this.

## Steps

1. Get the numeric order ID from the request. `#42` and `order 42` both mean `42`. If no ID was given, ask for it. Don't guess.
2. From the project root, run this, replacing `<order_id>` with the number:

   ```
   python tools/find_order.py <order_id>
   ```

   Pass only the number. For several orders, run the command once for each ID.
3. Answer from the JSON the script prints. Include only the details the user asked for. For a general request such as "find order 42", summarize the date, customer, product, quantity, and total.

## Results

| Exit code | Meaning | What to do |
|---|---|---|
| 0 | Order found | Report it. |
| 1 | No order has that ID | Say it wasn't found. Don't substitute a nearby ID. |
| 2 | Invalid ID or database error | Show the error message. Don't invent order data. |

`total_at_current_price` is the product's current price times the quantity. Orders don't store the price paid, so don't describe it as the amount charged.
