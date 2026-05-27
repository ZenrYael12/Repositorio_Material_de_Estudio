"""
Prueba de aceptación: Curso alternativo A2 - Administrador acepta material
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock


def test_administrador_puede_aceptar_material():
    """
    A2: Dado que el usuario es administrador
    Cuando hace clic en "✓ Aceptado"
    Entonces el sistema registra la aceptación y muestra mensaje de notificación
    """
    from Curso.DB.AccesoAdministradorState import AccesoAdministradorState

    state = AccesoAdministradorState()
    material_data = ["Actividades", "2025-I", "Vespertino", "PDF", "http://link", "1268"]

    state.material_aceptado(material_data)

    assert "se le notificará" in state.mensaje.lower()
    assert "aceptado" in state.mensaje.lower()