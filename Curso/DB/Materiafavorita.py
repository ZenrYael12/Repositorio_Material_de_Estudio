class Materiafavorita:
    def __init__(self, clave_usuario, clave_materia):
        self.set_clave_usuario(clave_usuario)
        self.set_clave_materia(clave_materia)

    def set_clave_usuario(self, clave_usuario):
        # agregar validación más adelante
        self.clave_usuario = clave_usuario

    def set_clave_materia(self, clave_materia):
        # agregar validación más adelante
        self.clave_materia = clave_materia
