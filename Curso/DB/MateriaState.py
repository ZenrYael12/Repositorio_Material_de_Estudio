import reflex as rx
import sqlite3 as sql
import os


class MateriaState(rx.State):
    materias: list[tuple] = []  # Cambiar a (clave, nombre)
    materia_seleccionada: str = ""
    materia_nombre_seleccionada: str = ""  # Nuevo: para mostrar el nombre
    resultados: list[tuple] = []

    def on_load(self):
        """Carga las materias como (clave, nombre)"""
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        DB_PATH = os.path.join(BASE_DIR, "repositorio.db")
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT clave, nombre FROM materias")
        self.materias = cursor.fetchall()  # Ahora es [(clave, nombre), ...]
        conn.close()
        print(f"Materias cargadas: {self.materias}")

    def seleccionar_materia(self, materia_option: str):
        """Recibe 'clave - nombre' y extrae la clave para buscar"""
        try:
            # El option viene como "1268 - Ingles III"
            if " - " in materia_option:
                clave, nombre = materia_option.split(" - ", 1)
                self.materia_seleccionada = clave
                self.materia_nombre_seleccionada = nombre
            else:
                # Fallback: si no hay " - ", usar como clave
                self.materia_seleccionada = materia_option
                self.materia_nombre_seleccionada = materia_option

            print(
                f"Buscando materiales para clave: {self.materia_seleccionada}, nombre: {self.materia_nombre_seleccionada}")

            # Usar la función de DBRepositorio que incluye clave_materia
            from Curso.DB.DBRepositorio import buscar_materiales_por_materia
            self.resultados = buscar_materiales_por_materia(self.materia_seleccionada)
            print(f"Resultados encontrados: {len(self.resultados)}")

        except Exception as e:
            print(f"Error al buscar materiales por materia: {e}")
            self.resultados = []

    def recargar_resultados(self):
        """Recarga los resultados después de eliminar"""
        if self.materia_seleccionada:
            self.seleccionar_materia(f"{self.materia_seleccionada} - {self.materia_nombre_seleccionada}")