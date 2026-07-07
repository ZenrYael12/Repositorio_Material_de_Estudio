import sqlite3 as sql
import os
from Curso.DB.Administrador import Administrador

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "repositorio.db")

class RegistroAdministrador():
	def __init__(self, db_path=DB_PATH):
		self.db_path = db_path

	def registrar_administrador(self, nombre, correo, contrasenia):
		try:
			administrador = Administrador(nombre, correo, contrasenia)
			self.insertar_en_base(administrador)
			return f"Administrador {administrador.nombre} registrado correctamente con clave {administrador.clave}."
		except Exception as e:
			return f"Error al registrar Administrador: {e}"

	def insertar_en_base(self, administrador):
		conn = sql.connect(self.db_path)
		cursor = conn.cursor()
		cursor.execute(
			"INSERT INTO administradores VALUES (?, ?, ?, ?)",
			(administrador.clave, administrador.nombre, administrador.correo, administrador.contrasenia)
			)
		conn.commit()
		conn.close()