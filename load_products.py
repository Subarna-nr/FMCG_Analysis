from psycopg2.extras import execute_batch
from app.db.connection import get_connection
from app.generators.products import generate_products


def load_products():
    conn = get_connection()
    cur = conn.cursor()

    products = generate_products()

    insert_sql = """
        INSERT INTO products
        (brand, sub_brand, category, sub_category, psku, sku, pack_size, mrp)
        VALUES (%(brand)s, %(sub_brand)s, %(category)s, %(sub_category)s,
                %(psku)s, %(sku)s, %(pack_size)s, %(mrp)s)
    """

    execute_batch(cur, insert_sql, products, page_size=500)
    conn.commit()

    print(f"Inserted {len(products)} SKUs")

    cur.close()
    conn.close()
