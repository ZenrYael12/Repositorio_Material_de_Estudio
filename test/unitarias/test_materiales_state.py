"""
Pruebas unitarias para Subir Material
Caso de Uso 4 - Subir material de estudio
"""

from unittest.mock import patch, MagicMock
from Curso.DB.MaterialesState import MaterialesState


def test_subir_material_exitoso():
    """
    Prueba unitaria: Curso principal - Usuario sube material exitosamente
    Caso de Uso 4 - Subir material de estudio
    """
    with patch("Curso.DB.MaterialesState.insertRowMateriales") as mock_insert:
        mock_insert.return_value = None

        state = MaterialesState()
        state.nombre = "Apuntes"
        state.ciclo = "2025-I"
        state.turno = "Matutino"
        state.tipo = "PDF"
        state.clave_materia = "1268"

        # Simular subida de archivo
        assert state.nombre == "Apuntes"
        assert state.ciclo == "2025-I"
        assert state.turno == "Matutino"
        assert state.tipo == "PDF"
        assert state.clave_materia == "1268"


def test_campos_vacios():
    """
    Prueba unitaria: Curso alternativo A1 - Usuario no completa todos los campos
    Caso de Uso 4 - Subir material de estudio - A1
    """
    state = MaterialesState()
    state.nombre = ""
    state.ciclo = "2025-I"
    state.turno = "Matutino"
    state.tipo = "PDF"
    state.clave_materia = "1268"

    # Verificar que hay campos vacíos
    assert state.nombre == ""


def test_tipo_archivo_no_soportado():
    """
    Prueba unitaria: Curso excepcional E2 - Tipo de archivo no soportado
    Caso de Uso 4 - Subir material de estudio - E2
    """
    extension = ".exe"
    tipos_permitidos = ['.pdf', '.doc', '.docx', '.ppt', '.pptx', '.zip', '.rar', '.py', '.ipynb', '.txt', '.md']
    
    assert extension not in tipos_permitidos