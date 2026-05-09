from Curso.DB.Academia import Academia
from Curso.DB.Carrera import Carrera
from Curso.DB.Materia import Materia
from Curso.DB.Material import Material
import pytest

def test_creacion_academia():
    a = Academia("A1", "Ciencias")
    assert a.clave == "A1"
    assert a.nombre == "Ciencias"
    assert a.carreras == []
    assert a.materias == []

def test_agregar_carrera():
    a = Academia("A1", "Ciencias")
    b = Carrera("B1", "Biologia", "A1")
    a.agregar_carrera(b)
    assert len(a.carreras) == 1

def test_crear_materia():
    a = Materia("1265","Introduccion a la ingenieria","IF","IS")
    assert a.clave == "1265"
    assert a.nombre == "Introduccion a la ingenieria"
    assert a.clave_academia == "IF"
    assert a.clave_carrera == "IS"

def test_agregar_material():
    a = Materia("1265","Introduccion a la ingenieria","IF","IS")
    b = Material("Apuntes","2024-1","Matutino","PDF","https:///","MM")
    a.agregar_material(b)
    assert len(a.materiales) == 1
    
def test_agregar_materia():
    a = Academia("A1", "Ciencias")
    a.agregar_materia(("M1", "Bases de Datos"))
    assert len(a.materias) == 1

def test_creacion_carrera():
    a = Carrera("MM", "Modelacion Matematica", "MM")
    assert a.clave == "MM"
    assert a.nombre == "Modelacion Matematica"
    assert a.clave_academia == "MM"
    assert a.materias == []

def test_agregar_materia_carrera():
    a = Carrera("MM", "Modelacion Matematica", "MM")
    b = Materia("01","Probabilidad 1","MM","MM")
    a.agregar_materia(b)
    assert len(a.materias) == 1

def test_crear_material():
    a = Material("Apuntes","2024-1","Matutino","PDF","https:///","MM")
    assert a.nombre == "Apuntes"
    assert a.ciclo == "2024-1"
    assert a.turno == "Matutino"
    assert a.tipo == "PDF"
    assert a.clave_materia == "MM"

def test_crear_material_erroneo():
    with pytest.raises(ValueError, match="nombre.*solo letras"):
        Material("123","2024-1","Matutino","PDF","https:///","MM")