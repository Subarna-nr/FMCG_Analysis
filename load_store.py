from app.db.connection import get_connection
from app.generators.store import generate_store


def load_store():
    conn = get_connection()
    cur = conn.cursor()

    stores = generate_store()

    query = """
        INSERT INTO stores (store)
        VALUES (%s)
        ON CONFLICT (store) DO NOTHING
    """

    for s in stores:
        cur.execute(query, (s["store"],))

    conn.commit()
    cur.close()
    conn.close()

    print("Store master loaded successfully")
