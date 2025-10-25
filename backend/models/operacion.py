from .db import Database

class Operacion:
    def __init__(self, id=None, descripcion=None, valor=None):
        self.id = id
        self.descripcion = descripcion
        self.valor = valor

class OperacionModel:
    def __init__(self):
        self.db = Database()

    def list(self):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, descripcion, valor FROM operaciones")
        rows = cursor.fetchall()
        cursor.close()
        conn.close()
        return rows

    def get(self, id):
        conn = self.db.get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, descripcion, valor FROM operaciones WHERE id = %s", (id,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()
        return row

    def create(self, operacion: Operacion):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO operaciones (descripcion, valor) VALUES (%s, %s)",
            (operacion.descripcion, operacion.valor)
        )
        conn.commit()
        new_id = cursor.lastrowid
        cursor.close()
        conn.close()
        return new_id

    def update(self, operacion: Operacion):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE operaciones SET descripcion = %s, valor = %s WHERE id = %s",
            (operacion.descripcion, operacion.valor, operacion.id)
        )
        conn.commit()
        affected = cursor.rowcount
        cursor.close()
        conn.close()
        return affected

    def delete(self, id):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM operaciones WHERE id = %s", (id,))
        conn.commit()
        affected = cursor.rowcount
        cursor.close()
        conn.close()
        return affected
