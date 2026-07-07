import sqlite3 as sql
from Curso.DB.Academia import Academia
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "repositorio.db")

def cargar_academias_desde_db():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()

    # Leer academias
    cursor.execute("SELECT clave, nombre FROM academias")
    academias_data = cursor.fetchall()
    
    academias = {}
    for clave, nombre in academias_data:
        academias[clave] = Academia(clave, nombre)

    # Leer carreras y asociarlas
    cursor.execute("SELECT clave, nombre, clave_colegio FROM carreras")
    carreras_data = cursor.fetchall()
    for clave, nombre, clave_academia in carreras_data:
        if clave_academia in academias:
            academias[clave_academia].agregar_carrera((clave, nombre))

    # Leer materias y asociarlas
    cursor.execute("SELECT clave, nombre, clave_Academia, clave_carrera FROM materias")
    materias_data = cursor.fetchall()
    for clave, nombre, clave_academia, clave_carrera in materias_data:
        if clave_academia in academias:
            academias[clave_academia].agregar_materia((clave, nombre))

    conn.close()
    return list(academias.values())

if __name__ == "__main__":
    academias = cargar_academias_desde_db()
    for academia in academias:
        print(academia)
