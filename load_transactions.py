import random
from datetime import datetime, timedelta
from psycopg2.extras import execute_batch

from app.db.connection import get_connection


def load_transactions():
    conn = get_connection()
    cur = conn.cursor()

    # ------------------------------------------
    # Fetch products
    # ------------------------------------------
    cur.execute("""
        SELECT product_id, selling_price
        FROM products
    """)
    products = cur.fetchall()

    if not products:
        raise Exception("Products table is empty. Load products first.")

    product_ids = [p[0] for p in products]
    price_map = {p[0]: float(p[1]) for p in products}

    # ------------------------------------------
    # Fetch orders
    # ------------------------------------------
    cur.execute("""
        SELECT order_id, total_items, order_date
        FROM orders
        ORDER BY order_id
    """)
    orders = cur.fetchall()

    if not orders:
        raise Exception("Orders table is empty. Load orders first.")

    print(f"Total orders found: {len(orders)}")

    # ------------------------------------------
    # Insert query (MATCHES TABLE)
    # ------------------------------------------
    insert_query = """
        INSERT INTO transactions (
            order_id,
            product_id,
            quantity,
            unit_price,
            line_total,
            created_at
        )
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    # ------------------------------------------
    # Generate transactions
    # ------------------------------------------
    BATCH_SIZE = 5000
    batch = []

    for idx, (order_id, total_items, order_date) in enumerate(orders, start=1):

        # 🔥 Monthly sales spike effect (1st & 10th)
        multiplier = 1.5 if order_date.day in (1, 10) else 1

        items = max(1, int(total_items * multiplier))

        for _ in range(items):
            product_id = random.choice(product_ids)

            quantity = random.choices(
                [1, 2, 3, 4, 5],
                weights=[50, 30, 10, 7, 3]
            )[0]

            unit_price = price_map[product_id]
            line_total = round(unit_price * quantity, 2)

            batch.append((
                order_id,
                product_id,
                quantity,
                unit_price,
                line_total,
                order_date
            ))

        if idx % 10000 == 0:
            print(f"Processed {idx} orders")

        if len(batch) >= BATCH_SIZE:
            execute_batch(cur, insert_query, batch, page_size=1000)
            conn.commit()
            batch.clear()

    if batch:
        execute_batch(cur, insert_query, batch, page_size=1000)
        conn.commit()

    cur.close()
    conn.close()

    print("✅ Transactions loaded successfully")
