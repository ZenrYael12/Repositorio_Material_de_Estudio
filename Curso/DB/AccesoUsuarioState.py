import reflex as rx
from Curso.DB.AccesoUsuario import AccesoUsuario

class AccesoUsuarioState(rx.State):
    correo: str = ""
    contrasenia: str = ""
    mensaje: str = ""
    favoritos: list[tuple] = []
    usuario_actual: dict = {}
    clave_usuario: str = ""
    usuario_logueado: bool = False
    materias_favoritas: dict[str, bool] = {}

    def actualizar_correo(self, correo: str):
        self.correo = correo

    def actualizar_contrasenia(self, contrasenia: str):
        self.contrasenia = contrasenia

    def acceder(self):
        acceso = AccesoUsuario()
        resultado = acceso.validar_acceso(self.correo, self.contrasenia)

        if resultado:
            self.usuario_actual = resultado
            self.clave_usuario = resultado['clave']
            self.usuario_logueado = True
            self.mensaje = f"Bienvenido {resultado['nombre']}"
            self.cargar_favoritos()
            return rx.redirect("/vistaFavoritos")
        else:
            self.usuario_logueado = False
            self.mensaje = "Correo o contraseña incorrectos."

    def cargar_favoritos(self):
        """Carga los favoritos del usuario actual"""
        if self.clave_usuario:
            acceso = AccesoUsuario()
            self.favoritos = acceso.obtener_favoritos(self.clave_usuario)
            print(f"Favoritos cargados: {len(self.favoritos)}")
            self.materias_favoritas = {}
            for fav in self.favoritos:
                if len(fav) > 5:
                    self.materias_favoritas[fav[5]] = True

    def agregar_a_favoritos(self, event=None):
        """Agrega un material a favoritos"""
        # Importar DENTRO de la función
        from Curso.DB.DBRepositorio import agregar_favorito

        # Extraer la clave_materia
        clave_materia = ""
        if isinstance(event, dict):
            clave_materia = event.get("value", "")

        print(f"DEBUG AGREGAR: Clave recibida: '{clave_materia}'")

        if not self.clave_usuario:
            self.mensaje = "Debes iniciar sesión"
            return rx.redirect("/areaAccederUsuario")

        if not clave_materia:
            self.mensaje = "✗ Error: No se recibió la clave"
            print(f"DEBUG: Evento completo: {event}")
            return

        if agregar_favorito(self.clave_usuario, clave_materia):
            self.mensaje = "✓ Añadido a favoritos"
            self.materias_favoritas[clave_materia] = True
            self.cargar_favoritos()
        else:
            self.mensaje = "✗ Ya está en favoritos"

    def agregar_a_favoritos_valor(self, clave_materia: str):
        """Agrega un material a favoritos - recibe valor directo"""
        from Curso.DB.DBRepositorio import agregar_favorito

        print(f"DEBUG AGREGAR VALOR DIRECTO: Clave recibida: '{clave_materia}'")

        if not self.clave_usuario:
            self.mensaje = "Debes iniciar sesión"
            return

        if not clave_materia:
            self.mensaje = "✗ Error: Sin clave"
            return

        if agregar_favorito(self.clave_usuario, clave_materia):
            self.mensaje = "✓ Añadido a favoritos"
            self.materias_favoritas[clave_materia] = True
            self.cargar_favoritos()
        else:
            self.mensaje = "✗ Ya está en favoritos"

    def eliminar_de_favoritos_valor(self, clave_materia: str):
        """Versión que recibe el valor directamente"""
        # Importar DENTRO de la función
        from Curso.DB.DBRepositorio import eliminar_favorito

        print(f"DEBUG ELIMINAR VALOR DIRECTO: Clave recibida: '{clave_materia}'")
        print(f"DEBUG: Tipo de clave_materia: {type(clave_materia)}")

        if not self.clave_usuario:
            self.mensaje = "Debes iniciar sesión"
            return

        # Verificar que clave_materia no sea None o vacío
        if not clave_materia or clave_materia == "None":
            self.mensaje = "✗ Error: Clave de materia inválida"
            print(f"DEBUG: clave_materia es inválida: {clave_materia}")
            return

        if eliminar_favorito(self.clave_usuario, clave_materia):
            self.mensaje = "✓ Eliminado de favoritos"
            if clave_materia in self.materias_favoritas:
                del self.materias_favoritas[clave_materia]
            self.cargar_favoritos()
            return rx.redirect("/vistaFavoritos")
        else:
            self.mensaje = "✗ Error al eliminar"

    # Puedes quitar esta función si no la usas
    def es_favorito(self, clave_materia: str) -> bool:
        """Verifica si un material es favorito del usuario actual"""
        if not self.clave_usuario:
            return False
        return clave_materia in self.materias_favoritas

    def logout(self):
        """Cerrar sesión del usuario"""
        self.usuario_logueado = False
        self.usuario_actual = {}
        self.clave_usuario = ""
        self.favoritos = []
        self.materias_favoritas = {}
        self.correo = ""
        self.contrasenia = ""
        self.mensaje = ""
        return rx.redirect("/")

    @rx.var
    def esta_logueado(self) -> bool:
        return self.usuario_logueado