class Material:
    def __init__(self, nombre, ciclo, turno, tipo, link, clave_materia):
        self.set_nombre(nombre)
        self.set_ciclo(ciclo)
        self.set_turno(turno)
        self.set_tipo(tipo)
        self.set_link(link)
        self.set_clave_materia(clave_materia)

    def set_nombre(self, nombre):
        if not nombre.replace(" ", "").isalpha():
            raise ValueError("El atributo 'nombre' debe contener solo letras.")
        self.nombre = nombre

    def set_ciclo(self, ciclo):
        # Agregar validacion mas adelante
        self.ciclo = ciclo

    def set_turno(self, turno):
        if not turno.replace(" ", "").isalpha():
            raise ValueError("El atributo 'turno' debe contener solo letras.")
        self.turno = turno

    def set_tipo(self, tipo):
        if not tipo.replace(" ", "").isalpha():
            raise ValueError("El atributo 'tipo' debe contener solo letras.")
        self.tipo = tipo

    def set_link(self, link):
        # agregar validacion mas adelante
        self.link = link

    def set_clave_materia(self, clave_materia):
        if not clave_materia.replace(" ", "").isalpha():
            raise ValueError("El atributo 'clave_materia' debe contener solo letras.")
        self.clave_materia = clave_materia

