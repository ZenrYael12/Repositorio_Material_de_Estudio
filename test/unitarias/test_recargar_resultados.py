"""
Prueba unitaria: Recarga de resultados después de eliminar material
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.MateriaState import MateriaState


def test_recargar_resultados_despues_de_eliminar():
    """
    Prueba que recargar_resultados() vuelve a buscar después de eliminar un material
    Esto asegura que la tabla se actualiza automáticamente
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = [("Material 1", "2025-I", "Matutino", "PDF", "http://link", "1268")]

        state = MateriaState()
        state.materia_seleccionada = "1268"
        state.materia_nombre_seleccionada = "Ingles III"
        state.recargar_resultados()

        mock_buscar.assert_called_once_with("1268")