import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.RegistroUsuario import RegistroUsuario

@patch("Curso.DB.RegistroUsuario.sql.connect")
def test_registrar_usuario_exitoso(mock_connect):
    # Mocks para conexión y cursor
    mock_conn = MagicMock()
    mock_cursor = MagicMock()
    mock_connect.return_value = mock_conn
    mock_conn.cursor.return_value = mock_cursor

    registro = RegistroUsuario()
    mensaje = registro.registrar_usuario("Kevin López", "kevin@example.com", "segura123")

    # Validar que se insertó correctamente con parámetros esperados
    assert "registrado correctamente con clave" in mensaje
    mock_cursor.execute.assert_called_once()
    mock_conn.commit.assert_called_once()
    mock_conn.close.assert_called_once()

@patch("Curso.DB.RegistroUsuario.sql.connect")
def test_registrar_usuario_invalido(mock_connect):
    registro = RegistroUsuario()

    # Nombre inválido (contiene número)
    mensaje = registro.registrar_usuario("Kevin1", "kevin@example.com", "123")

    assert "Error al registrar usuario" in mensaje
    mock_connect.assert_not_called()  # No debe conectarse a la base si falla antes
