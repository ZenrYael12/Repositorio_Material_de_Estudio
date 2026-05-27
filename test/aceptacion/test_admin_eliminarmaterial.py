"""
Prueba de aceptación: Curso alternativo A3 - Administrador elimina material
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock


def test_administrador_puede_eliminar_material():
    """
    A3: Dado que el usuario es administrador
    Cuando hace clic en "Eliminar"
    Entonces el sistema elimina el material de la base de datos
    """
    from Curso.DB.MaterialesState import MaterialesState

    with patch("Curso.DB.DBRepositorio.eliminar_material") as mock_eliminar:
        mock_eliminar.return_value = True

        state = MaterialesState()
        material_data = ["Actividades", "2025-I", "Vespertino", "PDF", "http://link", "1268"]

        state.eliminar_material(material_data)

        mock_eliminar.assert_called_once()
        assert "eliminado" in state.mensaje.lower()