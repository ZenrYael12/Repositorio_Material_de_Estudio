import reflex as rx
from Curso.DB.AccesoAdministrador import AccesoAdministrador


class AccesoAdministradorState(rx.State):
    correo: str = ""
    contrasenia: str = ""
    mensaje: str = ""
    admin_logueado: bool = False
    admin_info: dict = {}

    def actualizar_correo(self, correo: str):
        self.correo = correo

    def actualizar_contrasenia(self, contrasenia: str):
        self.contrasenia = contrasenia

    def acceder(self):
        acceso = AccesoAdministrador()
        resultado = acceso.validar_acceso(self.correo, self.contrasenia)

        if "Bienvenido" in resultado:
            self.admin_logueado = True
            self.mensaje = resultado
            # Extraer nombre del mensaje
            import re
            match = re.search(r"Bienvenido (.*?) \(", resultado)
            if match:
                self.admin_info = {"nombre": match.group(1)}
            return rx.redirect("/buscarMaterial")  # Redirigir después de login
        else:
            self.admin_logueado = False
            self.mensaje = resultado

    def material_aceptado(self, material_data: list):
        """Maneja cuando el administrador acepta un material"""
        print(f"DEBUG: material_aceptado llamado con: {material_data}")
        try:
            if material_data and len(material_data) >= 1:
                nombre = material_data[0]
                self.mensaje = f"✓ Se le notificará al alumno que el archivo '{nombre}' ha sido aceptado"
                print(f"DEBUG: Mensaje establecido: {self.mensaje}")
            else:
                self.mensaje = "✗ Error: Datos del material incompletos"
                print("DEBUG: Datos incompletos")
        except Exception as e:
            self.mensaje = f"✗ Error: {str(e)}"
            print(f"DEBUG: Error: {e}")

    def logout(self):
        self.admin_logueado = False
        self.admin_info = {}
        self.correo = ""
        self.contrasenia = ""
        self.mensaje = ""
        return rx.redirect("/")

    # REMOVER el @rx.var y usar directamente admin_logueado
    # @rx.var
    # def esta_logueado(self) -> bool:
    #     return self.admin_logueado