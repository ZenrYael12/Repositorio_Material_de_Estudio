from Curso.DB.Persona import Persona

class Administrador (Persona):
	def __init__(self, nombre, correo, contrasenia):
		super().__init__(nombre, correo, contrasenia)