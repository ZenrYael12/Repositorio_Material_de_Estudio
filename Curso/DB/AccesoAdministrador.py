import sqlite3 as sql
import os
DB_PATH = "C:/Users/yaelr/OneDrive/Documentos/Proyectos/RepositorioMaterialEstudio/Curso/DB/repositorio.db"

class AccesoAdministrador:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def validar_acceso(self, correo, contrasenia):
        conn = sql.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT nombre, clave FROM administradores WHERE correo = ? AND contrasenia = ?",
            (correo, contrasenia)
        )
        resultado = cursor.fetchone()
        conn.close()

        if resultado:
            nombre, clave = resultado
            return f"Bienvenido {nombre} (clave: {clave})"
        else:
            return "Correo o contraseña incorrectos."