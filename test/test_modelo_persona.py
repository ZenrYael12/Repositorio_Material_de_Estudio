import pytest
from Curso.DB.Persona import Persona
from Curso.DB.Usuario import Usuario
from Curso.DB.Administrador import Administrador
from Curso.DB.Materiafavorita import Materiafavorita

# -------------------
# TESTS PARA PERSONA
# -------------------

def test_persona_valida():
    persona = Persona("Juan Perez", "juanp@mail.com", "1234")
    assert persona.nombre == "Juan Perez"
    assert persona.correo == "juanp@mail.com"
    assert persona.contrasenia == "1234"
    assert persona.clave == "JUAJUA"  # Juan -> JUA, juanp -> JUA

def test_persona_nombre_invalido():
    with pytest.raises(ValueError, match="El atributo 'nombre' debe contener solo letras."):
        Persona("Juan123", "juan@mail.com", "1234")

def test_persona_correo_invalido():
    with pytest.raises(ValueError, match="Correo electrónico inválido."):
        Persona("Juan Perez", "juanmail.com", "1234")

# -------------------
# TESTS PARA USUARIO
# -------------------

def test_usuario_hereda_persona():
    usuario = Usuario("Ana Lopez", "ana.lopez@mail.com", "abcd")
    assert isinstance(usuario, Persona)
    assert usuario.nombre == "Ana Lopez"
    assert usuario.clave == "ANAANA"  # Ana -> ANA, ana -> ANA

def test_agregar_favoritos():
    usuario = Usuario("Luis Ramos", "luis@mail.com", "pass")
    fav = Materiafavorita("LUILUI", "IP")
    usuario.agregar_favoritos(fav)
    assert len(usuario.favoritos) == 1
    assert usuario.favoritos[0].clave_materia == "IP"

# -------------------
# TESTS PARA ADMINISTRADOR
# -------------------

def test_administrador_hereda_persona():
    admin = Administrador("Maria", "maria@mail.com", "admin123")
    assert isinstance(admin, Persona)
    assert admin.clave == "MARMAR"

# -------------------
# TESTS PARA MATERIAFAVORITA
# -------------------

def test_materiafavorita_valida():
    fav = Materiafavorita("USU123", "MAT456")
    assert fav.clave_usuario == "USU123"
    assert fav.clave_materia == "MAT456"
