import reflex as rx
import sqlite3 as sql
import os

class MateriasTablaState(rx.State):
    materias_con_clave: list[tuple[str, str]] = []

    def on_load(self):
        BASE_DIR = os.path.dirname(os.path.abspath(__file__))
        DB_PATH = os.path.join(BASE_DIR, "repositorio.db")
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT nombre, clave FROM materias")
        self.materias_con_clave = cursor.fetchall()
        conn.close()
