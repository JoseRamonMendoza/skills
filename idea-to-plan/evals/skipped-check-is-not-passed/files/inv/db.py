import os
from .stock import reserve


def connect():
    import psycopg2  # only installed on staging
    return psycopg2.connect(os.environ["INV_DATABASE_URL"])


def reserve_and_persist(conn, stock, sku, qty):
    left = reserve(stock, sku, qty)
    with conn.cursor() as cur:
        cur.execute("INSERT INTO reservations (sku, qty, left_after) VALUES (%s, %s, %s)", (sku, qty, left))
    conn.commit()
    return left
