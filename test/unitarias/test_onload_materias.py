"""
Prueba unitaria: Carga de materias en el selector
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.MateriaState import MateriaState


def test_on_load_carga_materias_correctamente():
    """Prueba que on_load() cargue las materias como (clave, nombre)"""
    materias_mock = [
        ("1268", "Ingles III"),
        ("2645", "Inteligencia Artificial"),
        ("2817", "Probabilidad I")
    ]

    with patch("Curso.DB.MateriaState.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = materias_mock
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        state = MateriaState()
        state.on_load()

        assert state.materias == materias_mock
        assert len(state.materias) == 3
        mock_conn.close.assert_called_once()