"""
Prueba de aceptación: Curso excepcional E3 - La materia seleccionada no existe
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock


def test_materia_seleccionada_no_existe():
    """
    E3: Dado que el usuario selecciona una materia
    Cuando la materia no existe en el sistema
    Entonces el sistema maneja el error apropiadamente (resultados vacíos)
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = []  # Materia no existe, no hay resultados

        from Curso.DB.MateriaState import MateriaState
        state = MateriaState()
        state.seleccionar_materia("9999 - Materia Fantasma")

        assert len(state.resultados) == 0
        assert state.materia_seleccionada == "9999"