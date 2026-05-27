"""
Prueba de aceptación: Curso excepcional E1 - No hay materiales disponibles
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock


def test_no_hay_materiales_para_materia_seleccionada():
    """
    E1: Dado que el usuario selecciona una materia
    Cuando la materia no tiene materiales asociados
    Entonces el sistema muestra resultados vacíos para que la UI muestre mensaje
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = []

        from Curso.DB.MateriaState import MateriaState
        state = MateriaState()
        state.seleccionar_materia("9999 - Materia Vacia")

        assert len(state.resultados) == 0