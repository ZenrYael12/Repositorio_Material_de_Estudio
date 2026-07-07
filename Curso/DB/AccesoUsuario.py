import sqlite3 as sql
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "repositorio.db")

class AccesoUsuario:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def validar_acceso(self, correo, contrasenia):
        conn = sql.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT clave, nombre FROM usuarios WHERE correo = ? AND contrasenia = ?",
            (correo, contrasenia)
        )
        resultado = cursor.fetchone()
        conn.close()

        if resultado:
            clave, nombre = resultado
            return {"clave": clave, "nombre": nombre}
        else:
            return None

    def obtener_favoritos(self, clave_usuario):
        conn = sql.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT mat.nombre, m.ciclo, m.turno, m.tipo, m.link, m.clave_materia
            FROM listafavoritos lf
            JOIN materias mat ON mat.clave = lf.clave_materia
            JOIN materiales m ON m.clave_materia = mat.clave
            WHERE lf.clave_usuario = ?
        """, (clave_usuario,))
        favoritos = cursor.fetchall()
        conn.close()

        # DEBUG
        print(f"DEBUG BD FAVORITOS: {favoritos}")
        if favoritos:
            print(f"DEBUG BD: Primer favorito: {favoritos[0]}")
            print(f"DEBUG BD: Longitud: {len(favoritos[0])}")

        return favoritos

