import sqlite3 as sql
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "repositorio.db")

def createDB():
    conn = sql.connect(DB_PATH)
    conn.commit()
    conn.close()

def createTableAcademias():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """create table academias(
	clave text primary key,
	nombre text
        )"""
    )
    conn.commit()
    conn.close()

def createTableCarreras():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """create table carreras(
	clave text primary key,
	nombre text,
	clave_academia text,
	foreign key (clave_academia) references academias(clave)
        )"""
    )
    conn.commit()
    conn.close()

def createTableMaterias():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """create table materias(
	clave text primary key,
	nombre text,
	clave_academia text,
	clave_carrera text,
	foreign key (clave_academia) references academias(clave),
	foreign key (clave_carrera) references carrera(clave)
        )"""
    )
    conn.commit()
    conn.close()

def createTableMateriales():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """create table materiales(
	nombre text,
	ciclo text,
	turno text,
	tipo text,
	link text,
	clave_materia text,
	foreign key (clave_materia) references materias(clave)
        )"""
    )
    conn.commit()
    conn.close()

def createTableUsuarios():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """create table usuarios(
        clave text primary key,
        nombre text,
        correo text,
        contrasenia text
        )
        """
    )
    conn.commit()
    conn.close()

def createTableAdministradores():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """create table administradores(
        clave text primary key,
        nombre text,
        correo text,
        contrasenia text
        )
        """
    )
    conn.commit()
    conn.close()

def createTableListaFavoritos():
    conn = sql.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute(
        """create table listafavoritos(
        clave_usuario text,
        clave_materia text,
        foreign key (clave_usuario) references usuarios(clave),
        foreign key (clave_materia) references materias(clave)
        )
        """
    )
    conn.commit()
    conn.close()

def insertRowAcademias(clave, nombre):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO academias VALUES (?, ?)", (clave, nombre))
        conn.commit()
        print("Academia insertada correctamente.")
    except Exception as e:
        print("Error al insertar academia:", e)
    finally:
        conn.close()

def insertRowCarreras(clave, nombre, clave_academia):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO carreras VALUES (?, ?, ?)", (clave, nombre, clave_academia))
        conn.commit()
        print("Carrera insertada correctamente.")
    except Exception as e:
        print("Error al insertar carrera:", e)
    finally:
        conn.close()

def insertRowMaterias(clave, nombre, clave_academia, clave_carrera):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO materias VALUES (?, ?, ?, ?)", (clave, nombre, clave_academia, clave_carrera))
        conn.commit()
        print("Materia insertada correctamente.")
    except Exception as e:
        print("Error al insertar materia:", e)
    finally:
        conn.close()

def insertRowMateriales(nombre, ciclo, turno, tipo, link, clave_materia):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO materiales VALUES (?, ?, ?, ?, ?, ?)",
                       (nombre, ciclo, turno, tipo, link, clave_materia))
        conn.commit()
        print("Material insertado correctamente.")
    except Exception as e:
        print("Error al insertar material:", e)
    finally:
        conn.close()

def insertRowUsuarios(clave, nombre, correo, contrasenia):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios VALUES (?, ?, ?, ?)", (clave, nombre, correo, contrasenia))
        conn.commit()
        print("Usuario insertado correctamente.")
    except Exception as e:
        print("Error al insertar usuario:", e)
    finally:
        conn.close()

def insertRowAdministradores(clave, nombre, correo, contrasenia):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO administradores VALUES (?, ?, ?, ?)", (clave, nombre, correo, contrasenia))
        conn.commit()
        print("Administrador insertado correctamente.")
    except Exception as e:
        print("Error al insertar administrador:", e)
    finally:
        conn.close()

def insertRowListaFavoritos(clave_usuario, clave_materia):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO listafavoritos VALUES (?, ?)", (clave_usuario, clave_materia))
        conn.commit()
        print("Lista de favoritos insertado correctamente.")
    except Exception as e:
        print("Error al insertar administrador:", e)
    finally:
        conn.close()

def eliminar_material(nombre: str, ciclo: str, turno: str, tipo: str, clave_materia: str) -> bool:
    """Elimina un material de la base de datos usando una combinación única de campos"""
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM materiales WHERE nombre = ? AND ciclo = ? AND turno = ? AND tipo = ? AND clave_materia = ?",
            (nombre, ciclo, turno, tipo, clave_materia)
        )
        conn.commit()
        success = cursor.rowcount > 0
        print(f"Material eliminado: {success}")
        return success
    except Exception as e:
        print(f"Error al eliminar material: {e}")
        return False
    finally:
        conn.close()

def buscar_materiales_por_materia(clave_materia: str) -> list[tuple]:
    """Busca materiales por materia INCLUYENDO clave_materia"""
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT nombre, ciclo, turno, tipo, link, clave_materia FROM materiales WHERE clave_materia = ?",
            (clave_materia,)
        )
        datos = cursor.fetchall()
        print(f"Materiales para materia '{clave_materia}': {len(datos)}")
        return datos
    except Exception as e:
        print(f"Error buscando materiales por materia: {e}")
        return []
    finally:
        conn.close()

def buscar_materiales_por_carrera(clave_carrera: str) -> list[tuple]:
    """Busca materiales por carrera INCLUYENDO clave_materia"""
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            """SELECT m.nombre, m.ciclo, m.turno, m.tipo, m.link, m.clave_materia 
               FROM materiales m 
               JOIN materias mat ON m.clave_materia = mat.clave
               WHERE mat.clave_carrera = ?""",
            (clave_carrera,)
        )
        datos = cursor.fetchall()
        print(f"Materiales para carrera '{clave_carrera}': {len(datos)}")
        return datos
    except Exception as e:
        print(f"Error buscando materiales por carrera: {e}")
        return []
    finally:
        conn.close()

def obtener_materiales() -> list[tuple]:
    """Obtiene todos los materiales de la base de datos"""
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM materiales ORDER BY nombre, ciclo DESC")
        datos = cursor.fetchall()
        print(f"Materiales obtenidos: {len(datos)}")
        return datos
    except Exception as e:
        print(f"Error al obtener materiales: {e}")
        return []
    finally:
        conn.close()

def readRowsAcademias():
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM academias")
        datos = cursor.fetchall()
        print(datos)
        return datos
    except Exception as e:
        print("Error al leer academias:", e)
        return []
    finally:
        conn.close()

def readRowsCarreras():
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM carreras")
        datos = cursor.fetchall()
        print(datos)
        return datos
    except Exception as e:
        print("Error al leer carreras:", e)
        return []
    finally:
        conn.close()

def readRowsMaterias():
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM materias")
        datos = cursor.fetchall()
        print(datos)
        return datos
    except Exception as e:
        print("Error al leer materias:", e)
        return []
    finally:
        conn.close()

def readRowsMateriales():
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM materiales")
        datos = cursor.fetchall()
        print(datos)
        return datos
    except Exception as e:
        print("Error al leer materiales:", e)
        return []
    finally:
        conn.close()

def readRowsUsuarios():
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM usuarios")
        datos = cursor.fetchall()
        print(datos)
        return datos
    except Exception as e:
        print("Error al leer usuarios:", e)
        return []
    finally:
        conn.close()

def readRowsAdministradores():
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM administradores")
        datos = cursor.fetchall()
        print(datos)
        return datos
    except Exception as e:
        print("Error al leer administradores:", e)
        return []
    finally:
        conn.close()

def readRowsListaFavoritos():
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM listafavoritos")
        datos = cursor.fetchall()
        print(datos)
        return datos
    except Exception as e:
        print("Error al leer lista de favoritos:", e)
        return []
    finally:
        conn.close()

def insertRowsAcademias(listaAcademias):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.executemany("INSERT INTO academias VALUES (?, ?)", listaAcademias)
        conn.commit()
        print("Lista de academias insertada correctamente.")
    except Exception as e:
        print("Error al insertar lista de academias:", e)
    finally:
        conn.close()

def insertRowsCarreras(listaCarreras):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.executemany("INSERT INTO carreras VALUES (?, ?, ?)", listaCarreras)
        conn.commit()
        print("Lista de carreras insertada correctamente.")
    except Exception as e:
        print("Error al insertar lista de carreras:", e)
    finally:
        conn.close()

def insertRowsMaterias(listaMaterias):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.executemany("INSERT INTO materias VALUES (?, ?, ?, ?)", listaMaterias)
        conn.commit()
        print("Lista de materias insertada correctamente.")
    except Exception as e:
        print("Error al insertar lista de materias:", e)
    finally:
        conn.close()

def insertRowsMateriales(listaMateriales):
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.executemany("INSERT INTO materiales VALUES (?, ?, ?, ?, ?, ?)", listaMateriales)
        conn.commit()
        print("Lista de materiales insertada correctamente.")
    except Exception as e:
        print("Error al insertar lista de materiales:", e)
    finally:
        conn.close()


def agregar_favorito(clave_usuario: str, clave_materia: str) -> bool:
    """Agrega un material a favoritos de un usuario"""
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()

        # Verificar si ya existe
        cursor.execute(
            "SELECT * FROM listafavoritos WHERE clave_usuario = ? AND clave_materia = ?",
            (clave_usuario, clave_materia)
        )
        if cursor.fetchone():
            print(f"El material {clave_materia} ya está en favoritos del usuario {clave_usuario}")
            return False

        # Insertar nuevo favorito
        cursor.execute(
            "INSERT INTO listafavoritos VALUES (?, ?)",
            (clave_usuario, clave_materia)
        )
        conn.commit()
        print(f"Material {clave_materia} agregado a favoritos del usuario {clave_usuario}")
        return True
    except Exception as e:
        print(f"Error al agregar favorito: {e}")
        return False
    finally:
        conn.close()


def eliminar_favorito(clave_usuario: str, clave_materia: str) -> bool:
    """Elimina un material de favoritos de un usuario"""
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "DELETE FROM listafavoritos WHERE clave_usuario = ? AND clave_materia = ?",
            (clave_usuario, clave_materia)
        )
        conn.commit()
        success = cursor.rowcount > 0
        print(f"Favorito eliminado: {success}")
        return success
    except Exception as e:
        print(f"Error al eliminar favorito: {e}")
        return False
    finally:
        conn.close()


def verificar_favorito(clave_usuario: str, clave_materia: str) -> bool:
    """Verifica si un material ya está en favoritos del usuario"""
    try:
        conn = sql.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM listafavoritos WHERE clave_usuario = ? AND clave_materia = ?",
            (clave_usuario, clave_materia)
        )
        return cursor.fetchone() is not None
    except Exception as e:
        print(f"Error al verificar favorito: {e}")
        return False
    finally:
        conn.close()
    
if __name__== "__main__":
    #createDB()
    #createTableAcademias()
    #createTableCarreras()
    #createTableMaterias()
    #createTableMateriales()

    
    listaAcademias = [
      ("LE", "Lenguas Extranjeras"),
       ("IF", "Informatica"),
       ("MM", "Matematicas")
    ]
    #insertRowsAcademias(listaAcademias)

    listaCarreras = [
        ("IS", "Ingenieria en Software", "IF"),
        ("MM", "Modelacion Matematica", "MM")
    ]
    #insertRowsCarreras(listaCarreras)

    listaMaterias = [
        ("1268","Ingles III", "LE", "null"),
        ("2645","Inteligencia Artificial", "IF", "IS"),
        ("2817","Probabilidad I", "MM", "MM")
    ]
    #insertRowsMaterias(listaMaterias)

    listaMateriales = [
       ("Actividades","2025-I", "Vespertino", "PDF", "https://drive.google.com/file/d/1zaqX9g6teUskoWWFG6C9RzQ9dnFTMFyO/view?usp=drive_link", "1268"),
        ("Apuntes","2025-I", "Matutino", "PDF", "https://drive.google.com/file/d/1Qlt40UIHtdisy3CZsFNqehpbar9kCWBb/view?usp=drive_link", "2645"),
        ("Guia Probabilidad","2025-I", "Matutino", "PDF", "https://drive.google.com/file/d/1N9P7CzYZD4oYIb0-SccFFpaM7QaNtne5/view?usp=drive_link", "2817")
    ]
    #insertRowsMateriales(listaMateriales) 
    
    readRowsAcademias()
    readRowsCarreras()
    readRowsMaterias()
    readRowsMateriales()
    #createTableUsuarios()
    #createTableAdministradores()
    #createTableListaFavoritos()
    readRowsUsuarios()
    readRowsAdministradores()
    #insertRowListaFavoritos("CARCAR", "1268")
    #insertRowListaFavoritos("CARCAR", "2817")
    readRowsListaFavoritos()
