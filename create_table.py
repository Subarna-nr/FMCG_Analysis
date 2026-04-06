import os
from app.db.connection import get_connection

def create_table():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT current_database();")
    print("Connected to DB:", cur.fetchone()[0])

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    schema_dir = os.path.join(BASE_DIR, "schema")

    schema_files = [
        "products.sql",
        "store.sql",
        "orders.sql",
        "transactions.sql"
    ]

    for file in schema_files:
        path = os.path.join(schema_dir, file)
        print("Executing:", path)

        with open(path, "r") as f:
            cur.execute(f.read())

    conn.commit()
    cur.close()
    conn.close()
if __name__ == "__main__":
    create_table()
