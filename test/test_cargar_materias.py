import pytest
import sqlite3
import os
from Curso.DB.MateriaState import MateriaState

@pytest.fixture
def db_temp(tmp_path):
    # Crear base de datos temporal
    db_path = tmp_path / "repositorio.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Crear tablas necesarias
    cursor.execute("CREATE TABLE materias (clave TEXT, nombre TEXT)")
    cursor.execute("CREATE TABLE materiales (nombre TEXT, ciclo TEXT, turno TEXT, tipo TEXT, link TEXT, clave_materia TEXT)")

    # Insertar datos
    cursor.execute("INSERT INTO materias VALUES ('MAT01', 'Matemáticas')")
    cursor.execute("INSERT INTO materiales VALUES ('Guía 1', '2025-I', 'Matutino', 'Guía', 'http://link', 'MAT01')")

    conn.commit()
    conn.close()

    return db_path

def test_on_load_y_buscar_con_db_temporal(monkeypatch, db_temp):
    # Monkeypatch __file__ para que use la ruta de tmp_path
    fake_file = os.path.join(os.path.dirname(db_temp), "fake_script.py")
    monkeypatch.setattr("Curso.DB.MateriaState.__file__", fake_file)

    # Inicializar estado
    state = MateriaState()
    state.on_load()

    # Verificar materias cargadas
    assert "Matemáticas" in state.materias

    # Seleccionar y buscar
    state.seleccionar_materia("Matemáticas")

    # Verificar resultados
    assert len(state.resultados) == 1
    assert state.resultados[0][0] == "Guía 1"
    assert state.resultados[0][4] == "http://link"
