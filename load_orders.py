from psycopg2.extras import execute_batch
from tqdm import tqdm

from app.db.connection import get_connection
from app.generators.orders import generate_orders


BATCH_SIZE = 5000


def fetch_stores(cur):
    """
    Fetch store_id and store type from DB
    """
    cur.execute("SELECT store_id, store FROM stores;")
    rows = cur.fetchall()

    return [{"store_id": r[0], "store": r[1]} for r in rows]


def load_orders(target_orders=800_000):
    conn = get_connection()
    cur = conn.cursor()

    stores = fetch_stores(cur)
    if not stores:
        raise Exception("Stores table is empty. Load stores first.")

    print(f"Fetched {len(stores)} stores")

    print("Generating orders...")
    orders = generate_orders(stores, target_orders)
    print(f"Generated {len(orders)} orders")

    insert_query = """
        INSERT INTO orders (
            order_date,
            store_id,
            total_items,
            total_order_value
        )
        VALUES (%s, %s, %s, %s)
    """

    print("Inserting orders into database...")
    for i in tqdm(range(0, len(orders), BATCH_SIZE)):
        batch = orders[i:i + BATCH_SIZE]

        execute_batch(
            cur,
            insert_query,
            [
                (
                    o["order_date"],
                    o["store_id"],
                    o["total_items"],
                    o["total_order_value"]
                )
                for o in batch
            ],
            page_size=BATCH_SIZE
        )

        conn.commit()

    cur.close()
    conn.close()

    print("Orders loaded successfully")
