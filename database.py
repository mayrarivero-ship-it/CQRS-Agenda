import sqlite3

def get_connection():
    return sqlite3.connect("agenda.db")

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS eventos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        descripcion TEXT,
        fecha TEXT,
        hora TEXT,
        lugar TEXT
    )
    """)

    conn.commit()
    conn.close()