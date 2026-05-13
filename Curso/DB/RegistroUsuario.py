import sqlite3 as sql
from Curso.DB.Usuario import Usuario

DB_PATH = "C:/Users/yaelr/OneDrive/Documentos/Proyectos/RepositorioMaterialEstudio/Curso/DB/repositorio.db"

class RegistroUsuario:
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path

    def registrar_usuario(self, nombre, correo, contrasenia):
        try:
            usuario = Usuario(nombre, correo, contrasenia)
            self.insertar_en_base(usuario)
            return f"Usuario {usuario.nombre} registrado correctamente con clave {usuario.clave}."
        except Exception as e:
            return f"Error al registrar usuario: {e}"

    def insertar_en_base(self, usuario):
        conn = sql.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO usuarios VALUES (?, ?, ?, ?)",
            (usuario.clave, usuario.nombre, usuario.correo, usuario.contrasenia)
        )
        conn.commit()
        conn.close()
