from database import get_connection

def obtener_eventos():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM eventos")
    eventos = cursor.fetchall()

    conn.close()
    return eventos