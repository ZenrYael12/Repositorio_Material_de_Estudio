class Materia:
    def __init__(self, clave, nombre, clave_academia, clave_carrera):
        self.clave = clave
        self.nombre = nombre
        self.clave_academia = clave_academia
        self.clave_carrera = clave_carrera
        self.materiales = []  # Lista de objetos Material

    def agregar_material(self, material):
        self.materiales.append(material)
