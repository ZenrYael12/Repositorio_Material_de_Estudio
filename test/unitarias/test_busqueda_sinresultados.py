"""
Prueba unitaria: Curso excepcional E1 - No hay materiales
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.MateriaState import MateriaState


def test_busqueda_sin_resultados():
    """
    Prueba E1: Curso excepcional - No hay materiales para la materia seleccionada
    El sistema debe mostrar resultados vacíos para que la UI muestre mensaje
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = []

        state = MateriaState()
        state.seleccionar_materia("9999 - Materia Sin Material")

        assert len(state.resultados) == 0
        assert state.resultados == []