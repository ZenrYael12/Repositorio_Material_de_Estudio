import reflex as rx
from Curso.DB.RegistroAdministrador import RegistroAdministrador

class RegistroAdministradorState(rx.State):
    nombre: str = ""
    correo: str = ""
    contrasenia: str = ""
    mensaje: str = ""

    def actualizar_nombre(self, nombre: str):
        self.nombre = nombre

    def actualizar_correo(self, correo: str):
        self.correo = correo

    def actualizar_contrasenia(self, contrasenia: str):
        self.contrasenia = contrasenia

    def registrar(self):
        controller = RegistroAdministrador()
        self.mensaje = controller.registrar_administrador(
            self.nombre, self.correo, self.contrasenia
        )