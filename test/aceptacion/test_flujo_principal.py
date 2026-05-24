"""
Prueba de aceptación: Flujo principal completo
Caso de Uso 1 - Buscar Material por Materia

Flujo:
1. Usuario hace clic en "Buscar por Materia"
2. Usuario selecciona una materia del desplegable
3. Sistema muestra tabla con resultados
4. Usuario hace clic en "Ver" y se abre enlace
"""

import pytest
from unittest.mock import patch, MagicMock


def test_usuario_puede_ver_lista_de_materias():
    """Paso 1 y 2: Usuario ve el selector con todas las materias disponibles"""
    materias_esperadas = [
        ("1268", "Ingles III"),
        ("2645", "Inteligencia Artificial"),
        ("2817", "Probabilidad I")
    ]

    with patch("Curso.DB.MateriaState.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = materias_esperadas
        mock_conn.cursor.return_value = mock_cursor
        mock_connect.return_value = mock_conn

        from Curso.DB.MateriaState import MateriaState
        state = MateriaState()
        state.on_load()

        assert len(state.materias) == 3
        assert state.materias[0][0] == "1268"
        assert state.materias[0][1] == "Ingles III"


def test_usuario_selecciona_materia_y_ve_materiales():
    """Paso 3, 4 y 5: Selecciona materia y ve los materiales asociados"""
    materiales_mock = [
        ("Actividades", "2025-I", "Vespertino", "PDF", "http://drive.google.com/link1", "1268"),
        ("Apuntes", "2025-I", "Matutino", "PDF", "http://drive.google.com/link2", "1268")
    ]

    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = materiales_mock

        from Curso.DB.MateriaState import MateriaState
        state = MateriaState()
        state.seleccionar_materia("1268 - Ingles III")

        assert len(state.resultados) == 2
        assert state.resultados[0][0] == "Actividades"
        assert state.resultados[1][0] == "Apuntes"


def test_usuario_puede_abrir_enlace_del_material():
    """Paso 6: Usuario hace clic en "Ver" y se abre el enlace"""
    materiales_mock = [
        ("Actividades", "2025-I", "Vespertino", "PDF", "https://drive.google.com/file/d/123", "1268")
    ]

    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = materiales_mock

        from Curso.DB.MateriaState import MateriaState
        state = MateriaState()
        state.seleccionar_materia("1268 - Ingles III")

        enlace = state.resultados[0][4]
        assert enlace.startswith("http")
        assert "drive.google.com" in enlace or "https://" in enlace