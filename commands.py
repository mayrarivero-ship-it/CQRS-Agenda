from database import get_connection

def crear_evento(titulo, descripcion, fecha, hora, lugar):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO eventos (titulo, descripcion, fecha, hora, lugar) VALUES (?, ?, ?, ?, ?)",
        (titulo, descripcion, fecha, hora, lugar)
    )

    conn.commit()
    conn.close()


def eliminar_evento(evento_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM eventos WHERE id = ?",
        (evento_id,)
    )

    conn.commit()
    conn.close()


def editar_evento(id, titulo, descripcion, fecha, hora, lugar):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE eventos
        SET titulo=?, descripcion=?, fecha=?, hora=?, lugar=?
        WHERE id=?
    """, (titulo, descripcion, fecha, hora, lugar, id))

    conn.commit()
    conn.close()