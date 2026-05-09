class Academia:
    def __init__(self, clave, nombre):
        self.clave = clave
        self.nombre = nombre
        self.carreras = []    # Lista de objetos Carrera
        self.materias = []    # Lista de objetos Materia

    def agregar_carrera(self, carrera):
        self.carreras.append(carrera)

    def agregar_materia(self, materia):
        self.materias.append(materia)

    def __str__(self):
        return f"Academia({self.clave}, {self.nombre}, {len(self.carreras)} carreras, {len(self.materias)} materias)"


