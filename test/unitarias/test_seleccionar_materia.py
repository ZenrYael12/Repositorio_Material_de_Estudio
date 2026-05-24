"""
Prueba unitaria: Selección de materia del desplegable
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.MateriaState import MateriaState


def test_seleccionar_materia_formato_correcto():
    """
    Prueba que seleccionar_materia() procesa correctamente el formato
    Recibe "clave - nombre" y extrae clave y nombre por separado
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = [
            ("Actividades", "2025-I", "Vespertino", "PDF", "http://link1", "1268")
        ]

        state = MateriaState()
        state.seleccionar_materia("1268 - Ingles III")

        assert state.materia_seleccionada == "1268"
        assert state.materia_nombre_seleccionada == "Ingles III"
        mock_buscar.assert_called_once_with("1268")


def test_seleccionar_materia_sin_formato_guion():
    """
    Prueba que seleccionar_materia() maneja fallback cuando el formato
    no contiene " - " (ejemplo: solo recibe la clave)
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = []

        state = MateriaState()
        state.seleccionar_materia("1268")

        assert state.materia_seleccionada == "1268"
        assert state.materia_nombre_seleccionada == "1268"