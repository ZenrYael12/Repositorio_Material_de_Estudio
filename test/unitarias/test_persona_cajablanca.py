"""
Pruebas de caja blanca para la clase Persona
Cobertura del 100% - Todos los métodos y todas las rutas
"""

import pytest
from Curso.DB.Persona import Persona


class TestPersonaCajaBlanca:
    """Pruebas de caja blanca para Persona"""

    # ========== MÉTODO: set_nombre ==========

    def test_set_nombre_valido_ruta_1(self):
        """Ruta 1: Nombre válido (solo letras)"""
        p = Persona("Juan Perez", "juan@alumnos.uacm.edu.mx", "123")
        assert p.nombre == "Juan Perez"

    def test_set_nombre_valido_con_espacios_ruta_1(self):
        """Ruta 1: Nombre válido con múltiples espacios"""
        p = Persona("Juan   Carlos   Perez", "juan@alumnos.uacm.edu.mx", "123")
        assert p.nombre == "Juan   Carlos   Perez"

    def test_set_nombre_invalido_con_numeros_ruta_2(self):
        """Ruta 2: Nombre inválido (contiene números)"""
        with pytest.raises(ValueError, match="El atributo 'nombre' debe contener solo letras."):
            Persona("Juan123", "juan@alumnos.uacm.edu.mx", "123")

    def test_set_nombre_invalido_con_simbolos_ruta_2(self):
        """Ruta 2: Nombre inválido (contiene símbolos)"""
        with pytest.raises(ValueError, match="El atributo 'nombre' debe contener solo letras."):
            Persona("Juan@Perez", "juan@alumnos.uacm.edu.mx", "123")

    def test_set_nombre_vacio_ruta_2(self):
        """Ruta 2: Nombre vacío (no es letra)"""
        with pytest.raises(ValueError, match="El atributo 'nombre' debe contener solo letras."):
            Persona("", "juan@alumnos.uacm.edu.mx", "123")

    # ========== MÉTODO: set_correo ==========

    # Rutas válidas
    def test_set_correo_valido_alumnos_ruta_1(self):
        """Ruta 1: Correo válido institucional (@alumnos.uacm.edu.mx)"""
        p = Persona("Juan", "juan.perez@alumnos.uacm.edu.mx", "123")
        assert p.correo == "juan.perez@alumnos.uacm.edu.mx"

    def test_set_correo_valido_estudiante_ruta_1(self):
        """Ruta 1: Correo válido institucional (@estudiante.uacm.edu.mx)"""
        p = Persona("Maria", "maria@estudiante.uacm.edu.mx", "123")
        assert p.correo == "maria@estudiante.uacm.edu.mx"

    def test_set_correo_valido_con_subdominio_ruta_1(self):
        """Ruta 1: Correo válido con subdominio"""
        p = Persona("Juan", "juan@alumnos.uacm.edu.mx", "123")
        assert p.correo == "juan@alumnos.uacm.edu.mx"

    # Rutas inválidas
    def test_set_correo_invalido_sin_arroba_ruta_2(self):
        """Ruta 2: Correo inválido (no tiene @)"""
        with pytest.raises(ValueError, match="Correo electrónico inválido."):
            Persona("Juan", "juanperezalumnos.uacm.edu.mx", "123")

    def test_set_correo_invalido_sin_punto_ruta_3(self):
        """Ruta 3: Correo inválido (no tiene . después de @)"""
        with pytest.raises(ValueError, match="Correo electrónico inválido."):
            Persona("Juan", "juan@alumnosuacmedumx", "123")

    def test_set_correo_invalido_gmail_ruta_4(self):
        """Ruta 4: Correo inválido (Gmail no permitido) - Dominio no institucional"""
        with pytest.raises(ValueError, match="El correo debe ser institucional"):
            Persona("Juan", "juan@gmail.com", "123")

    def test_set_correo_invalido_hotmail_ruta_4(self):
        """Ruta 4: Correo inválido (Hotmail no permitido)"""
        with pytest.raises(ValueError, match="El correo debe ser institucional"):
            Persona("Juan", "juan@hotmail.com", "123")

    def test_set_correo_invalido_outlook_ruta_4(self):
        """Ruta 4: Correo inválido (Outlook no permitido)"""
        with pytest.raises(ValueError, match="El correo debe ser institucional"):
            Persona("Juan", "juan@outlook.com", "123")

    def test_set_correo_invalido_dominio_incompleto_ruta_4(self):
        """Ruta 4: Correo inválido (dominio sin .mx)"""
        with pytest.raises(ValueError, match="El correo debe ser institucional"):
            Persona("Juan", "juan@alumnos.uacm.edu", "123")

    def test_set_correo_invalido_dominio_incorrecto_ruta_4(self):
        """Ruta 4: Correo inválido (dominio incorrecto)"""
        with pytest.raises(ValueError, match="El correo debe ser institucional"):
            Persona("Juan", "juan@uacm.edu.mx", "123")

    def test_set_correo_invalido_vacio_ruta_2(self):
        """Ruta 2: Correo vacío"""
        with pytest.raises(ValueError, match="Correo electrónico inválido."):
            Persona("Juan", "", "123")

    # ========== MÉTODO: set_contrasenia ==========

    def test_set_contrasenia_cualquier_valor_ruta_1(self):
        """Ruta 1: Contraseña puede ser cualquier valor (sin validación)"""
        p = Persona("Juan", "juan@alumnos.uacm.edu.mx", "abc123!@#")
        assert p.contrasenia == "abc123!@#"

    def test_set_contrasenia_vacia_ruta_1(self):
        """Ruta 1: Contraseña vacía también es aceptada"""
        p = Persona("Juan", "juan@alumnos.uacm.edu.mx", "")
        assert p.contrasenia == ""

    # ========== MÉTODO: generar_clave ==========

    def test_generar_clave_nombre_y_correo_normales_ruta_1(self):
        """Ruta 1: Nombre y correo normales (>3 letras cada uno)"""
        p = Persona("Fernando Lopez", "fernando@alumnos.uacm.edu.mx", "123")
        # Fernando Lopez -> FER + FER = FERFER
        assert p.clave == "FERFER"

    def test_generar_clave_nombre_con_espacios_ruta_2(self):
        """Ruta 2: Nombre con espacios múltiples"""
        p = Persona("  Juan   Carlos  ", "juancarlos@alumnos.uacm.edu.mx", "123")
        # Juan Carlos -> JUA + JUA = JUAJUA
        assert p.clave == "JUAJUA"

    def test_generar_clave_correo_con_guion_ruta_3(self):
        """Ruta 3: Correo con guion antes del @"""
        p = Persona("Maria", "maria-fernanda@alumnos.uacm.edu.mx", "123")
        # maria-fernanda -> MAR + MAR = MARMAR
        assert p.clave == "MARMAR"

    def test_generar_clave_correo_con_punto_ruta_3(self):
        """Ruta 3: Correo con punto antes del @"""
        p = Persona("Luis", "luis.alberto@estudiante.uacm.edu.mx", "123")
        # luis.alberto -> LUI + LUI = LUILUI
        assert p.clave == "LUILUI"

    def test_generar_clave_nombre_corto_ruta_4(self):
        """Ruta 4: Nombre de menos de 3 letras"""
        p = Persona("Ana", "ana@alumnos.uacm.edu.mx", "123")
        # Ana -> ANA + ANA = ANAANA
        assert p.clave == "ANAANA"

    def test_generar_clave_nombre_de_2_letras_ruta_4(self):
        """Ruta 4: Nombre de 2 letras"""
        p = Persona("Lu", "lulu@alumnos.uacm.edu.mx", "123")
        # Lu -> LU (toma 2 letras porque solo tiene 2) + LUL = LULUL
        assert p.clave == "LULUL"

    def test_generar_clave_nombre_de_1_letra_ruta_4(self):
        """Ruta 4: Nombre de 1 letra"""
        p = Persona("A", "ana@alumnos.uacm.edu.mx", "123")
        # A -> A + ANA = AANA
        assert p.clave == "AANA"

    def test_generar_clave_correo_corto_ruta_5(self):
        """Ruta 5: Correo con menos de 3 caracteres antes del @"""
        p = Persona("Juan", "jo@alumnos.uacm.edu.mx", "123")
        # Juan -> JUA + JO = JUAJO
        assert p.clave == "JUAJO"

    def test_generar_clave_correo_de_2_caracteres_ruta_5(self):
        """Ruta 5: Correo con 2 caracteres antes del @"""
        p = Persona("Carlos", "ca@alumnos.uacm.edu.mx", "123")
        # Carlos -> CAR + CA = CARCA
        assert p.clave == "CARCA"

    def test_generar_clave_correo_de_1_caracter_ruta_5(self):
        """Ruta 5: Correo con 1 carácter antes del @"""
        p = Persona("Maria", "m@alumnos.uacm.edu.mx", "123")
        # Maria -> MAR + M = MARM
        assert p.clave == "MARM"

    def test_generar_clave_nombre_y_correo_cortos_ruta_4_y_5(self):
        """Ruta 4 y 5: Nombre de 2 letras y correo de 2 caracteres"""
        p = Persona("Lu", "lo@alumnos.uacm.edu.mx", "123")
        # Lu -> LU + LO = LULO
        assert p.clave == "LULO"

    def test_generar_clave_nombre_empieza_en_minuscula_ruta_1(self):
        """Ruta 1: Nombre empieza en minúscula (debe convertirse a mayúscula)"""
        p = Persona("fernando lopez", "fernando@alumnos.uacm.edu.mx", "123")
        # fernando lopez -> FER + FER = FERFER
        assert p.clave == "FERFER"

    def test_generar_clave_correo_con_mayusculas_ruta_1(self):
        """Ruta 1: Correo con mayúsculas (debe convertirse a mayúscula)"""
        p = Persona("Juan", "JUAN@ALUMNOS.UACM.EDU.MX", "123")
        # JUAN -> JUA + JUA = JUAJUA
        assert p.clave == "JUAJUA"