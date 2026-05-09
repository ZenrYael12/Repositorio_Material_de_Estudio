from Curso.DB.Persona import Persona

class Usuario (Persona):
	def __init__(self, nombre, correo, contrasenia):
		super().__init__(nombre, correo, contrasenia)
		self.favoritos = []  # Lista de objetos Materiafavorita

	def agregar_favoritos(self, materiafavorita):
		self.favoritos.append(materiafavorita)