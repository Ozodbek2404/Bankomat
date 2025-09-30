import psycopg2

DB_NAME = "bankomat"
DB_USER = "postgres"
DB_PASSWORD = "1"
DB_HOST = "localhost"
DB_PORT = "5432"


def get_connection():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST,
        port=DB_PORT
    )


def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id SERIAL PRIMARY KEY,
            seria VARCHAR(16) UNIQUE NOT NULL,
            pin_code VARCHAR(4) NOT NULL,
            phone_number VARCHAR(13) NOT NULL,
            owner VARCHAR(100) NOT NULL,
            balance NUMERIC DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()
