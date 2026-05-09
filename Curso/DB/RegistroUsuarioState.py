import reflex as rx
from Curso.DB.RegistroUsuario import RegistroUsuario

class RegistroUsuarioState(rx.State):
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
        controller = RegistroUsuario()
        self.mensaje = controller.registrar_usuario(
            self.nombre, self.correo, self.contrasenia
        )
