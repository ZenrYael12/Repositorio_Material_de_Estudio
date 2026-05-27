"""
Prueba unitaria: Búsqueda de materiales por materia
Caso de Uso 1 - Buscar Material por Materia
"""

import pytest
from unittest.mock import patch, MagicMock
from Curso.DB.MateriaState import MateriaState


def test_busqueda_retorna_materiales_con_campos_completos():
    """
    Prueba que la búsqueda retorna materiales con los 6 campos requeridos:
    nombre, ciclo, turno, tipo, link, clave_materia
    """
    materiales_mock = [
        ("Actividades", "2025-I", "Vespertino", "PDF", "http://link1", "1268"),
        ("Apuntes", "2025-I", "Matutino", "PDF", "http://link2", "1268")
    ]

    with patch("Curso.DB.DBRepositorio.buscar_materiales_por_materia") as mock_buscar:
        mock_buscar.return_value = materiales_mock

        state = MateriaState()
        state.seleccionar_materia("1268 - Ingles III")

        assert len(state.resultados) == 2
        # Verificar primer material
        assert state.resultados[0][0] == "Actividades"   # nombre
        assert state.resultados[0][1] == "2025-I"       # ciclo
        assert state.resultados[0][2] == "Vespertino"   # turno
        assert state.resultados[0][3] == "PDF"          # tipo
        assert state.resultados[0][4] == "http://link1" # link
        assert state.resultados[0][5] == "1268"         # clave_materia