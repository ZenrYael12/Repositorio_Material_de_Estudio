import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.RegistroAdministrador import RegistroAdministrador

def test_registrar_administrador_exitoso():
    with patch("Curso.DB.RegistroAdministrador.sql.connect") as mock_connect:
        # Preparar mocks
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        # Instanciar y probar
        registro = RegistroAdministrador()
        mensaje = registro.registrar_administrador("Laura Núñez", "laura@mail.com", "adminpass")

        # Verificar que se llamó a execute correctamente
        mock_cursor.execute.assert_called_once()
        args = mock_cursor.execute.call_args[0]
        assert args[0] == "INSERT INTO administradores VALUES (?, ?, ?, ?)"
        assert args[1][1] == "Laura Núñez"
        assert args[1][2] == "laura@mail.com"
        assert args[1][3] == "adminpass"

        # Verificar que se cerró y comprometió la conexió
