import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.AccesoAdministrador import AccesoAdministrador

def test_validar_acceso_exitoso():
    with patch("Curso.DB.AccesoAdministrador.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = ("Ana Gómez", "AD123")
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        acceso = AccesoAdministrador()
        mensaje = acceso.validar_acceso("ana@mail.com", "pass123")

        mock_cursor.execute.assert_called_once_with(
            "SELECT nombre, clave FROM administradores WHERE correo = ? AND contrasenia = ?",
            ("ana@mail.com", "pass123")
        )
        mock_conn.close.assert_called_once()

        assert mensaje == "Bienvenido Ana Gómez (clave: AD123)"

def test_validar_acceso_fallido():
    with patch("Curso.DB.AccesoAdministrador.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchone.return_value = None  # No se encontró coincidencia
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        acceso = AccesoAdministrador()
        mensaje = acceso.validar_acceso("invalido@mail.com", "wrongpass")

        assert mensaje == "Correo o contraseña incorrectos."
        mock_conn.close.assert_called_once()
