import sqlite3 as sql
import os
import pytest
from unittest.mock import patch, MagicMock
from Curso.DB import DBRepositorio


def test_obtener_academias_no_vacio():
    conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
    cursor = conn.cursor()
    instruccion = f"SELECT * FROM academias"
    cursor.execute(instruccion)
    datos = cursor.fetchall()
    conn.close()
    assert datos != []

def test_obtener_carreras_no_vacio():
    conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
    cursor = conn.cursor()
    instruccion = f"SELECT * FROM carreras"
    cursor.execute(instruccion)
    datos = cursor.fetchall()
    conn.close()
    assert datos != []

def test_obtener_materias_no_vacio():
    conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
    cursor = conn.cursor()
    instruccion = f"SELECT * FROM materias"
    cursor.execute(instruccion)
    datos = cursor.fetchall()
    conn.close()
    assert datos != []

def test_obtener_materiales_no_vacio():
    conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
    cursor = conn.cursor()
    instruccion = f"SELECT * FROM materiales"
    cursor.execute(instruccion)
    datos = cursor.fetchall()
    conn.close()
    assert datos != []

def test_obtener_academias_tiene_informacion():
	conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
	cursor = conn.cursor()
	instruccion = f"SELECT * FROM academias"
	cursor.execute(instruccion)
	datos = cursor.fetchall()
	conn.close()
	assert len(datos) > 0

def test_obtener_carreras_tiene_informacion():
	conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
	cursor = conn.cursor()
	instruccion = f"SELECT * FROM carreras"
	cursor.execute(instruccion)
	datos = cursor.fetchall()
	conn.close()
	assert len(datos) > 0

def test_obtener_materias_tiene_informacion():
	conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
	cursor = conn.cursor()
	instruccion = f"SELECT * FROM materias"
	cursor.execute(instruccion)
	datos = cursor.fetchall()
	conn.close()
	assert len(datos) > 0

def test_obtener_materiales_tiene_informacion():
	conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
	cursor = conn.cursor()
	instruccion = f"SELECT * FROM materiales"
	cursor.execute(instruccion)
	datos = cursor.fetchall()
	conn.close()
	assert len(datos) > 0

def test_obtener_academias_datos_contienen_informacion():
	conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
	cursor = conn.cursor()
	instruccion = f"SELECT * FROM academias"
	cursor.execute(instruccion)
	datos = cursor.fetchall()
	conn.close()
	for dato in datos:
		assert len(dato) > 0

def test_obtener_carreras_datos_contienen_informacion():
	conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
	cursor = conn.cursor()
	instruccion = f"SELECT * FROM carreras"
	cursor.execute(instruccion)
	datos = cursor.fetchall()
	conn.close()
	for dato in datos:
		assert len(dato) > 0

def test_obtener_materias_datos_contienen_informacion():
	conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
	cursor = conn.cursor()
	instruccion = f"SELECT * FROM materias"
	cursor.execute(instruccion)
	datos = cursor.fetchall()
	conn.close()
	for dato in datos:
		assert len(dato) > 0

def test_obtener_materiales_datos_contienen_informacion():
	conn = sql.connect("C:/Users/KEVIN/OneDrive/Escritorio/Curso/Curso/DB/repositorio.db")
	cursor = conn.cursor()
	instruccion = f"SELECT * FROM materiales"
	cursor.execute(instruccion)
	datos = cursor.fetchall()
	conn.close()
	for dato in datos:
		assert len(dato) > 0


def test_insertRowAcademias():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.insertRowAcademias("A1", "Ciencias")

        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO academias VALUES (?, ?)",
            ("A1", "Ciencias")
        )
        mock_conn.commit.assert_called_once()
        mock_conn.close.assert_called_once()


def test_readRowsAcademias():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [("A1", "Ciencias")]
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.readRowsAcademias()

        mock_cursor.execute.assert_called_once_with("SELECT * FROM academias")
        mock_conn.close.assert_called_once()

def test_insertRowCarreras():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.insertRowCarreras("CS", "Ciencias Sociales", "CS")

        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO carreras VALUES (?, ?, ?)",
            ("CS", "Ciencias Sociales", "CS")
        )
        mock_conn.commit.assert_called_once()
        mock_conn.close.assert_called_once()


def test_readRowsCarreras():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [("CS", "Ciencias Sociales", "CS")]
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.readRowsCarreras()

        mock_cursor.execute.assert_called_once_with("SELECT * FROM carreras")
        mock_conn.close.assert_called_once()

def test_insertRowMaterias():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.insertRowMaterias("IP", "Introduccion a la programacion","IF","IS")

        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO materias VALUES (?, ?, ?, ?)",
            ("IP", "Introduccion a la programacion", "IF", "IS")
        )
        mock_conn.commit.assert_called_once()
        mock_conn.close.assert_called_once()


def test_readRowsMaterias():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [("IP", "Introduccion a la programacion","IF","IS")]
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.readRowsMaterias()

        mock_cursor.execute.assert_called_once_with("SELECT * FROM materias")
        mock_conn.close.assert_called_once()

def test_insertRowMateriales():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.insertRowMateriales("Proyecto final", "2019-2","Matutino","PDF","https://","1234")

        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO materiales VALUES (?, ?, ?, ?, ?, ?)",
            ("Proyecto final", "2019-2", "Matutino", "PDF", "https://", "1234")
        )

        mock_conn.commit.assert_called_once()
        mock_conn.close.assert_called_once()


def test_readRowsMateriales():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [("Proyecto final", "2019-2","Matutino","PDF","https://","1234")]
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.readRowsMateriales()

        mock_cursor.execute.assert_called_once_with("SELECT * FROM materiales")
        mock_conn.close.assert_called_once()

def test_insertRowUsuarios():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.insertRowUsuarios("U1", "Kevin", "kevin@example.com", "1234pass")

        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO usuarios VALUES (?, ?, ?, ?)",
            ("U1", "Kevin", "kevin@example.com", "1234pass")
        )
        mock_conn.commit.assert_called_once()
        mock_conn.close.assert_called_once()


def test_readRowsUsuarios():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [("U1", "Kevin", "kevin@example.com", "1234pass")]
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        resultados = DBRepositorio.readRowsUsuarios()

        mock_cursor.execute.assert_called_once_with("SELECT * FROM usuarios")
        mock_conn.close.assert_called_once()
        assert resultados == [("U1", "Kevin", "kevin@example.com", "1234pass")]


def test_insertRowAdministradores():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.insertRowAdministradores("A1", "Admin", "admin@example.com", "adminpass")

        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO administradores VALUES (?, ?, ?, ?)",
            ("A1", "Admin", "admin@example.com", "adminpass")
        )
        mock_conn.commit.assert_called_once()
        mock_conn.close.assert_called_once()


def test_readRowsAdministradores():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [("A1", "Admin", "admin@example.com", "adminpass")]
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        resultados = DBRepositorio.readRowsAdministradores()

        mock_cursor.execute.assert_called_once_with("SELECT * FROM administradores")
        mock_conn.close.assert_called_once()
        assert resultados == [("A1", "Admin", "admin@example.com", "adminpass")]


def test_insertRowListaFavoritos():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        DBRepositorio.insertRowListaFavoritos("U1", "M1")

        mock_cursor.execute.assert_called_once_with(
            "INSERT INTO listafavoritos VALUES (?, ?)",
            ("U1", "M1")
        )
        mock_conn.commit.assert_called_once()
        mock_conn.close.assert_called_once()


def test_readRowsListaFavoritos():
    with patch("Curso.DB.DBRepositorio.sql.connect") as mock_connect:
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_cursor.fetchall.return_value = [("U1", "M1")]
        mock_connect.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor

        resultados = DBRepositorio.readRowsListaFavoritos()

        mock_cursor.execute.assert_called_once_with("SELECT * FROM listafavoritos")
        mock_conn.close.assert_called_once()
        assert resultados == [("U1", "M1")]

