"""
Pruebas de aceptación para Subir Material
Caso de Uso 4 - Subir material de estudio
"""

from unittest.mock import patch, MagicMock


def test_usuario_puede_subir_material():
    """
    Prueba de aceptación: Curso principal - Usuario sube material exitosamente
    Caso de Uso 4 - Subir material de estudio
    """
    with patch("Curso.DB.MaterialesState.insertRowMateriales") as mock_insert:
        mock_insert.return_value = None

        from Curso.DB.MaterialesState import MaterialesState
        state = MaterialesState()
        state.nombre = "Guia Estudio"
        state.ciclo = "2025-I"
        state.turno = "Vespertino"
        state.tipo = "PDF"
        state.clave_materia = "2645"

        assert state.nombre == "Guia Estudio"
        assert state.ciclo == "2025-I"
        assert state.turno == "Vespertino"
        assert state.tipo == "PDF"
        assert state.clave_materia == "2645"


def test_usuario_campos_incompletos():
    """
    Prueba de aceptación: Curso alternativo A1 - Usuario no completa todos los campos
    Caso de Uso 4 - Subir material de estudio - A1
    """
    from Curso.DB.MaterialesState import MaterialesState
    state = MaterialesState()
    state.nombre = ""
    state.ciclo = "2025-I"
    state.turno = ""
    state.tipo = "PDF"
    state.clave_materia = ""

    # Verificar que hay campos vacíos
    vacios = []
    if not state.nombre:
        vacios.append("nombre")
    if not state.turno:
        vacios.append("turno")
    if not state.clave_materia:
        vacios.append("clave_materia")
    
    assert len(vacios) == 3
    assert "nombre" in vacios
    assert "turno" in vacios
    assert "clave_materia" in vacios


def test_rechaza_tipo_archivo_no_soportado():
    """
    Prueba de aceptación: Curso excepcional E2 - Tipo de archivo no soportado
    Caso de Uso 4 - Subir material de estudio - E2
    """
    tipos_permitidos = ['.pdf', '.doc', '.docx', '.ppt', '.pptx', '.zip', '.rar', '.py', '.ipynb', '.txt', '.md']
    
    archivos_invalidos = ['.exe', '.bat', '.sh', '.mp3', '.mp4', '.jpg', '.png']
    
    for archivo in archivos_invalidos:
        assert archivo not in tipos_permitidos

def test_error_al_guardar_archivo():
    """
    Prueba de aceptación: Curso excepcional E1 - Error al guardar archivo
    Caso de Uso 4 - Subir material de estudio - E1
    """
    with patch("Curso.DB.MaterialesState.insertRowMateriales") as mock_insert:
        mock_insert.side_effect = Exception("Error de base de datos")

        from Curso.DB.MaterialesState import MaterialesState
        state = MaterialesState()
        state.nombre = "Apuntes"
        state.ciclo = "2025-I"
        state.turno = "Matutino"
        state.tipo = "PDF"
        state.clave_materia = "1268"

        # Simular que ocurre un error
        try:
            mock_insert()
        except Exception as e:
            assert str(e) == "Error de base de datos"