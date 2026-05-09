from unittest.mock import patch, MagicMock
from Curso.DB.Cargar_Informacion import cargar_academias_desde_db
from Curso.DB.Academia import Academia


def test_cargar_academias_con_mock():
    # Datos simulados
    academias_data = [("A1", "Ciencias")]
    carreras_data = [("C1", "Física", "A1")]
    materias_data = [("M1", "Álgebra", "A1", "C1")]

    # Mock para cursor
    mock_cursor = MagicMock()
    mock_cursor.fetchall.side_effect = [academias_data, carreras_data, materias_data]

    # Mock para conexión
    mock_conn = MagicMock()
    mock_conn.cursor.return_value = mock_cursor

    # Mock de sqlite3.connect
    with patch("Curso.DB.Cargar_Informacion.sql.connect", return_value=mock_conn):
        academias = cargar_academias_desde_db()

    # Validaciones
    assert len(academias) == 1
    a = academias[0]
    assert a.clave == "A1"
    assert a.nombre == "Ciencias"
    assert ("C1", "Física") in a.carreras
    assert ("M1", "Álgebra") in a.materias
