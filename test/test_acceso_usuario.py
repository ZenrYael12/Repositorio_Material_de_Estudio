import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.AccesoUsuario import AccesoUsuario

def test_validar_acceso_exitoso():
    with patch("Curso.DB.AccesoUsuario.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        # Simulamos que fetchone devuelve clave y nombre
        mock_cursor.fetchone.return_value = ("US123", "Juan Perez")
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        acceso = AccesoUsuario()
        resultado = acceso.validar_acceso("juan@mail.com", "pass123")

        mock_cursor.execute.assert_called_once_with(
            "SELECT clave, nombre FROM usuarios WHERE correo = ? AND contrasenia = ?",
            ("juan@mail.com", "pass123")
        )
        mock_conn.close.assert_called_once()

        assert resultado == {"clave": "US123", "nombre": "Juan Perez"}

def test_validar_acceso_fallido():
    with patch("Curso.DB.AccesoUsuario.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        # Simulamos que fetchone devuelve None (usuario no encontrado)
        mock_cursor.fetchone.return_value = None
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        acceso = AccesoUsuario()
        resultado = acceso.validar_acceso("noexiste@mail.com", "wrongpass")

        mock_cursor.execute.assert_called_once_with(
            "SELECT clave, nombre FROM usuarios WHERE correo = ? AND contrasenia = ?",
            ("noexiste@mail.com", "wrongpass")
        )
        mock_conn.close.assert_called_once()

        assert resultado is None

def test_obtener_favoritos():
    with patch("Curso.DB.AccesoUsuario.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        # Simulamos que fetchall devuelve una lista de favoritos
        mock_cursor.fetchall.return_value = [
            ("Introducción a la Programación", "1", "Matutino", "Teórica", "http://link1"),
            ("Matemáticas", "2", "Vespertino", "Práctica", "http://link2")
        ]
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        acceso = AccesoUsuario()
        favoritos = acceso.obtener_favoritos("US123")

        mock_cursor.execute.assert_called_once_with(
            """
            SELECT mat.nombre, m.ciclo, m.turno, m.tipo, m.link
            FROM listafavoritos lf
            JOIN materias mat ON mat.clave = lf.clave_materia
            JOIN materiales m ON m.clave_materia = mat.clave
            WHERE lf.clave_usuario = ?
        """,
            ("US123",)
        )
        mock_conn.close.assert_called_once()

        assert favoritos == [
            ("Introducción a la Programación", "1", "Matutino", "Teórica", "http://link1"),
            ("Matemáticas", "2", "Vespertino", "Práctica", "http://link2")
        ]
