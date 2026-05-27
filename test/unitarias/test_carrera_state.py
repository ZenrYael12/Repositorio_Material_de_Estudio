"""
Pruebas unitarias para CarreraState
Caso de Uso 2 - Buscar Material por Carrera
"""

from unittest.mock import patch, MagicMock
from Curso.DB.CarreraState import CarreraState


def test_carga_carreras():
    """Unitaria: on_load() carga carreras como (clave, nombre)"""
    carreras_mock = [("IS", "Ingenieria en Software"), ("MM", "Modelacion Matematica")]

    with patch("Curso.DB.CarreraState.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = carreras_mock
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        state = CarreraState()
        state.on_load()

        assert state.carreras == carreras_mock
        assert len(state.carreras) == 2


def test_seleccionar_carrera():
    """Unitaria: seleccionar_carrera() procesa 'clave - nombre' y busca"""
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_carrera") as mock_buscar:
        mock_buscar.return_value = [("Material 1", "2025-I", "Matutino", "PDF", "http://link", "IS")]

        state = CarreraState()
        state.seleccionar_carrera("IS - Ingenieria en Software")

        assert state.carrera_seleccionada == "IS"
        assert state.carrera_nombre_seleccionada == "Ingenieria en Software"
        mock_buscar.assert_called_once_with("IS")