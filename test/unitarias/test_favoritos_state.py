"""
Pruebas unitarias para Favoritos
Caso de Uso 3 - Agregar materia a favoritos
"""

from unittest.mock import patch, MagicMock
from Curso.DB.AccesoUsuarioState import AccesoUsuarioState


def test_agregar_favoritos():
    """
    Prueba unitaria: Curso principal - Usuario añade material a favoritos
    Caso de Uso 3 - Agregar materia a favoritos
    """
    with patch("Curso.DB.DBRepositorio.agregar_favorito") as mock_agregar:
        mock_agregar.return_value = True

        state = AccesoUsuarioState()
        state.clave_usuario = "USUARIO123"
        state.agregar_a_favoritos_valor("1268")

        mock_agregar.assert_called_once_with("USUARIO123", "1268")
        assert state.mensaje == "Añadido a favoritos"


def test_eliminar_favoritos():
    """
    Prueba unitaria: Curso alternativo A1 - Usuario elimina material de favoritos
    Caso de Uso 3 - Agregar materia a favoritos - A1
    """
    with patch("Curso.DB.DBRepositorio.eliminar_favorito") as mock_eliminar:
        mock_eliminar.return_value = True

        state = AccesoUsuarioState()
        state.clave_usuario = "USUARIO123"
        state.eliminar_de_favoritos_valor("1268")

        mock_eliminar.assert_called_once_with("USUARIO123", "1268")
        assert state.mensaje == "Eliminado de favoritos"


def test_material_ya_en_favoritos():
    """
    Prueba unitaria: Curso excepcional E1 - El material ya está en favoritos
    Caso de Uso 3 - Agregar materia a favoritos - E1
    """
    with patch("Curso.DB.DBRepositorio.agregar_favorito") as mock_agregar:
        mock_agregar.return_value = False  # False significa que ya existe

        state = AccesoUsuarioState()
        state.clave_usuario = "USUARIO123"
        state.agregar_a_favoritos_valor("1268")

        mock_agregar.assert_called_once_with("USUARIO123", "1268")
        assert state.mensaje == "Ya está en favoritos"