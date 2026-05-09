class Persona:
    def __init__(self, nombre, correo, contrasenia):
        self.set_nombre(nombre)
        self.set_correo(correo)
        self.set_contrasenia(contrasenia)
        self.generar_clave()  # Se genera al final con los valores ya validados

    def generar_clave(self):
        # Tomar las 3 primeras letras del nombre (sin espacios)
        nombre_part = self.nombre.replace(" ", "")[:3].upper()
        # Tomar las 3 primeras letras antes del @ del correo
        correo_usuario = self.correo.split("@")[0][:3].upper()
        self.clave = nombre_part + correo_usuario

    def set_nombre(self, nombre):
        if not nombre.replace(" ", "").isalpha():
            raise ValueError("El atributo 'nombre' debe contener solo letras.")
        self.nombre = nombre

    def set_correo(self, correo):
        if "@" not in correo or "." not in correo:
            raise ValueError("Correo electrónico inválido.")
        self.correo = correo

    def set_contrasenia(self, contrasenia):
        #agregar validacion mas adelante
        self.contrasenia = contrasenia
