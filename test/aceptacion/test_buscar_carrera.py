"""
Pruebas de aceptación para Buscar Material por Carrera
Caso de Uso 2
"""

from unittest.mock import patch, MagicMock


def test_flujo_principal_usuario_selecciona_carrera():
    """
    Aceptación: Usuario selecciona carrera y ve materiales
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_carrera") as mock_buscar:
        mock_buscar.return_value = [
            ("Actividades IA", "2025-I", "Vespertino", "PDF", "http://link1", "2645"),
            ("Apuntes IA", "2025-I", "Matutino", "PDF", "http://link2", "2645")
        ]

        from Curso.DB.CarreraState import CarreraState
        state = CarreraState()
        state.seleccionar_carrera("IS - Ingenieria en Software")

        assert len(state.resultados) == 2
        assert state.resultados[0][0] == "Actividades IA"
        assert state.resultados[1][0] == "Apuntes IA"


def test_carrera_sin_materiales():
    """
    Aceptación: Carrera seleccionada no tiene materiales Curso excepcional E1
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_carrera") as mock_buscar:
        mock_buscar.return_value = []

        from Curso.DB.CarreraState import CarreraState
        state = CarreraState()
        state.seleccionar_carrera("MM - Modelacion Matematica")

        assert len(state.resultados) == 0

def test_carrera_no_existe():
    """
    Prueba de aceptación: Curso excepcional E3 - La carrera seleccionada no existe
    Buscar Material por Carrera - E3
    """
    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_carrera") as mock_buscar:
        mock_buscar.return_value = []

        from Curso.DB.CarreraState import CarreraState
        state = CarreraState()
        state.seleccionar_carrera("XXX - Carrera Fantasma")

        assert state.carrera_seleccionada == "XXX"
        assert len(state.resultados) == 0