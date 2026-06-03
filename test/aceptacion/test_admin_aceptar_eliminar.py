"""
Pruebas de aceptación para Administrador (A2 y A3)
Caso de Uso 4 - Subir material de estudio
"""

from unittest.mock import patch, MagicMock


def test_admin_acepta_material():
    """
    Prueba de aceptación: Curso alternativo A2 - Administrador acepta material
    Caso de Uso 4 - Subir material de estudio - A2
    """
    from Curso.DB.AccesoAdministradorState import AccesoAdministradorState

    state = AccesoAdministradorState()
    material_data = ["Actividades", "2025-I", "Vespertino", "PDF", "http://link", "1268"]

    state.material_aceptado(material_data)

    assert "notificará" in state.mensaje.lower() or "aceptado" in state.mensaje.lower()


def test_admin_elimina_material():
    """
    Prueba de aceptación: Curso alternativo A3 - Administrador elimina material
    Caso de Uso 4 - Subir material de estudio - A3
    """
    with patch("Curso.DB.DBRepositorio.eliminar_material") as mock_eliminar:
        mock_eliminar.return_value = True

        from Curso.DB.MaterialesState import MaterialesState
        state = MaterialesState()
        material_data = ["Actividades", "2025-I", "Vespertino", "PDF", "http://link", "1268"]

        state.eliminar_material(material_data)

        assert "eliminado" in state.mensaje.lower()