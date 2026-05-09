import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.CarreraState import CarreraState


def test_on_load():
    # Datos que devolverá fetchall en la consulta de carreras
    carreras_data = [("Ingeniería",), ("Medicina",)]

    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = carreras_data

    mock_conn = MagicMock()
    mock_conn.cursor.return_value = mock_cursor

    with patch("Curso.DB.CarreraState.sql.connect", return_value=mock_conn):
        state = CarreraState()
        state.on_load()

    # Debe cargar los nombres de carreras
    assert state.carreras == ["Ingeniería", "Medicina"]
    mock_cursor.execute.assert_called_once_with("SELECT nombre FROM carreras")
    mock_conn.close.assert_called_once()


def test_seleccionar_carrera_y_buscar():
    # Datos que devolverá fetchall en la consulta de buscar resultados
    resultados_data = [
        ("Material 1", "2025-I", "Matutino", "PDF", "link1", "Materia A"),
        ("Material 2", "2025-II", "Vespertino", "DOC", "link2", "Materia B"),
    ]

    mock_cursor = MagicMock()
    mock_cursor.fetchall.return_value = resultados_data

    mock_conn = MagicMock()
    mock_conn.cursor.return_value = mock_cursor

    with patch("Curso.DB.CarreraState.sql.connect", return_value=mock_conn):
        state = CarreraState()
        state.seleccionar_carrera("Ingeniería")

    # Verificamos que la carrera seleccionada es la correcta
    assert state.carrera_seleccionada == "Ingeniería"
    # La búsqueda carga los resultados simulados
    assert state.resultados == resultados_data

    expected_query = """
        SELECT m.nombre, m.ciclo, m.turno, m.tipo, m.link, mat.nombre
        FROM materiales m
        JOIN materias mat ON m.clave_materia = mat.clave
        JOIN carreras c ON mat.clave_carrera = c.clave
        WHERE c.nombre = ?
        """
    mock_cursor.execute.assert_called_once_with(expected_query, ("Ingeniería",))
    mock_conn.close.assert_called_once()
