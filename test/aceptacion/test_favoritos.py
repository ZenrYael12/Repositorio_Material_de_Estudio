"""
Pruebas de aceptación para Favoritos
Caso de Uso 3 - Agregar materia a favoritos
"""

from unittest.mock import patch, MagicMock


def test_usuario_logueado_puede_añadir_favoritos():
    """
    Prueba de aceptación: Curso principal - Usuario añade material a favoritos
    Caso de Uso 3 - Agregar materia a favoritos
    """
    with patch("Curso.DB.DBRepositorio.agregar_favorito") as mock_agregar:
        mock_agregar.return_value = True

        from Curso.DB.AccesoUsuarioState import AccesoUsuarioState
        state = AccesoUsuarioState()
        state.clave_usuario = "USUARIO123"
        state.agregar_a_favoritos_valor("1268")

        assert state.mensaje == "Añadido a favoritos"


def test_usuario_puede_eliminar_favoritos():
    """
    Prueba de aceptación: Curso alternativo A1 - Usuario elimina material de favoritos
    Caso de Uso 3 - Agregar materia a favoritos - A1
    """
    with patch("Curso.DB.DBRepositorio.eliminar_favorito") as mock_eliminar:
        mock_eliminar.return_value = True

        from Curso.DB.AccesoUsuarioState import AccesoUsuarioState
        state = AccesoUsuarioState()
        state.clave_usuario = "USUARIO123"
        state.eliminar_de_favoritos_valor("1268")

        assert state.mensaje == "Eliminado de favoritos"


def test_no_puede_añadir_material_repetido():
    """
    Prueba de aceptación: Curso excepcional E1 - El material ya está en favoritos
    Caso de Uso 3 - Agregar materia a favoritos - E1
    """
    with patch("Curso.DB.DBRepositorio.agregar_favorito") as mock_agregar:
        mock_agregar.return_value = False  # Ya existe

        from Curso.DB.AccesoUsuarioState import AccesoUsuarioState
        state = AccesoUsuarioState()
        state.clave_usuario = "USUARIO123"
        state.agregar_a_favoritos_valor("1268")

        assert state.mensaje == "Ya está en favoritos"