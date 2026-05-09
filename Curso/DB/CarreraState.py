import reflex as rx
import sqlite3 as sql
import os


class CarreraState(rx.State):
    carreras: list[tuple] = []  # Cambiar a (clave, nombre)
    carrera_seleccionada: str = ""
    carrera_nombre_seleccionada: str = ""  # Nuevo: para mostrar el nombre
    resultados: list[tuple] = []

    def on_load(self):
        """Carga las carreras como (clave, nombre)"""
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        DB_PATH = os.path.join(BASE_DIR, "repositorio.db")
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT clave, nombre FROM carreras")
        self.carreras = cursor.fetchall()  # Ahora es [(clave, nombre), ...]
        conn.close()
        print(f"Carreras cargadas: {self.carreras}")

    def seleccionar_carrera(self, carrera_option: str):
        """Recibe 'clave - nombre' y extrae la clave para buscar"""
        try:
            # El option viene como "IS - Ingenieria en Software"
            if " - " in carrera_option:
                clave, nombre = carrera_option.split(" - ", 1)
                self.carrera_seleccionada = clave
                self.carrera_nombre_seleccionada = nombre
            else:
                # Fallback: si no hay " - ", usar como clave
                self.carrera_seleccionada = carrera_option
                self.carrera_nombre_seleccionada = carrera_option

            print(
                f"Buscando materiales para carrera clave: {self.carrera_seleccionada}, nombre: {self.carrera_nombre_seleccionada}")

            # Usar la función de DBRepositorio que incluye clave_materia
            from Curso.DB.DBRepositorio import buscar_materiales_por_carrera
            self.resultados = buscar_materiales_por_carrera(self.carrera_seleccionada)
            print(f"Resultados encontrados: {len(self.resultados)}")

        except Exception as e:
            print(f"Error al buscar materiales por carrera: {e}")
            self.resultados = []

    def recargar_resultados(self):
        """Recarga los resultados después de eliminar"""
        if self.carrera_seleccionada:
            self.seleccionar_carrera(f"{self.carrera_seleccionada} - {self.carrera_nombre_seleccionada}")