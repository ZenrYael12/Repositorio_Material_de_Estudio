from Curso.Curso import (
    index,
    buscarMaterial,
    subirMaterial,
    areaRegistro,
    areaAcceso,
    registrarUsuario,
    registrarAdministrador,
    areaAccederUsuario,
    areaAccederAdministrador,
    vistaFavoritos,
)

def test_index_renderiza():
    componente = index()
    assert componente is not None
    assert hasattr(componente, "render")

def test_buscar_material_renderiza():
    componente = buscarMaterial()
    assert componente is not None
    assert hasattr(componente, "render")

def test_subir_material_renderiza():
    componente = subirMaterial()
    assert componente is not None
    assert hasattr(componente, "render")

def test_area_registro_renderiza():
    componente = areaRegistro()
    assert componente is not None
    assert hasattr(componente, "render")

def test_area_acceso_renderiza():
    componente = areaAcceso()
    assert componente is not None
    assert hasattr(componente, "render")

def test_registrar_usuario_renderiza():
    componente = registrarUsuario()
    assert componente is not None
    assert hasattr(componente, "render")

def test_registrar_administrador_renderiza():
    componente = registrarAdministrador()
    assert componente is not None
    assert hasattr(componente, "render")

def test_area_acceder_usuario_renderiza():
    componente = areaAccederUsuario()
    assert componente is not None
    assert hasattr(componente, "render")

def test_area_acceder_administrador_renderiza():
    componente = areaAccederAdministrador()
    assert componente is not None
    assert hasattr(componente, "render")

def test_vista_favoritos_renderiza():
    componente = vistaFavoritos()
    assert componente is not None
    assert hasattr(componente, "render")


