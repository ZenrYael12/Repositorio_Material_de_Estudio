class Carrera:
    def __init__(self, clave, nombre, clave_academia):
        self.clave = clave
        self.nombre = nombre
        self.clave_academia = clave_academia
        self.materias = []  # Lista de objetos Materia

    def agregar_materia(self, materia):
        self.materias.append(materia)
