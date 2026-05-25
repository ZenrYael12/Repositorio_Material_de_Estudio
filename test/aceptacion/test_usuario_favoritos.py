"""
Prueba de aceptación: Curso alternativo A1 - Usuario añade material a favoritos
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock


def test_usuario_logueado_puede_añadir_a_favoritos():
    """
    A1: Dado que el usuario está logueado
    Cuando hace clic en "Añadir" en un material
    Entonces el sistema guarda el material en favoritos y muestra mensaje
    """
    from Curso.DB.AccesoUsuarioState import AccesoUsuarioState

    with patch("Curso.DB.DBRepositorio.agregar_favorito") as mock_agregar:
        mock_agregar.return_value = True

        state = AccesoUsuarioState()
        state.clave_usuario = "USUARIO123"
        state.agregar_a_favoritos_valor("1268")

        mock_agregar.assert_called_once_with("USUARIO123", "1268")
        assert state.mensaje == "✓ Añadido a favoritos"