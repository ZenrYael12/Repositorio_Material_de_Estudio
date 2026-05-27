"""
Prueba de aceptación: Curso excepcional E2 - Error de conexión a base de datos
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock


def test_error_conexion_base_datos():
    """
    E2: Dado que el usuario intenta buscar materiales
    Cuando hay un error de conexión a la base de datos
    Entonces el sistema maneja el error sin crashear
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.side_effect = Exception("Connection error")

        from Curso.DB.MateriaState import MateriaState
        state = MateriaState()

        # No debe lanzar excepción
        try:
            state.seleccionar_materia("1268 - Ingles III")
        except Exception:
            pytest.fail("El sistema debe manejar el error de conexión sin crashear")