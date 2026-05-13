import reflex as rx
import os
from pathlib import Path
from Curso.DB.CarreraState import CarreraState
from Curso.DB.DBRepositorio import insertRowMateriales
from Curso.DB.MateriaState import MateriaState

UPLOAD_FOLDER = Path("assets/uploads")
UPLOAD_FOLDER.mkdir(exist_ok=True)

TIPOS_PERMITIDOS = ['.pdf', '.doc', '.docx', '.ppt', '.pptx', '.zip', '.rar', '.py', '.md']

class MaterialesState(rx.State):
    nombre: str = ""
    ciclo: str = ""
    turno: str = ""
    tipo: str = ""
    clave_materia: str = ""
    mensaje: str = ""
    materiales_existentes: list[tuple] = []

    def actualizar_nombre(self, nombre: str):
        self.nombre = nombre

    def actualizar_ciclo(self, ciclo: str):
        self.ciclo = ciclo

    def actualizar_turno(self, turno: str):
        self.turno = turno

    def actualizar_tipo(self, tipo: str):
        self.tipo = tipo

    def actualizar_clave_materia(self, clave_materia: str):
        self.clave_materia = clave_materia

    async def handle_upload(self, files: list[rx.UploadFile]):
        #Campos obligatorios
        if not self.nombre or not self.nombre.strip():
            self.mensaje = "Error: El campo 'Nombre' es obligatorio"
            return
        if not self.ciclo or not self.ciclo.strip():
            self.mensaje = "Error: El campo 'Ciclo' es obligatorio"
            return
        if not self.turno or not self.turno.strip():
            self.mensaje = "Error: El campo 'Turno' es obligatorio"
            return
        if not self.tipo or not self.tipo.strip():
            self.mensaje = "Error: El campo 'Tipo' es obligatorio"
            return
        if not self.clave_materia or not self.clave_materia.strip():
            self.mensaje = "Error: El campo 'Clave de materia' es obligatorio"
            return

        for file in files:
            #Tipo de archivo permitido
            extension = os.path.splitext(file.name)[1].lower()
            if extension not in TIPOS_PERMITIDOS:
                self.mensaje = f"Error: Tipo de archivo '{extension}' no soportado. Permitidos: {', '.join(TIPOS_PERMITIDOS)}"
                return

            data = await file.read()
            save_path = UPLOAD_FOLDER / file.name
            save_path.write_bytes(data)
            local_path_str = f"/uploads/{file.name}"

            insertRowMateriales(
                nombre=self.nombre,
                ciclo=self.ciclo,
                turno=self.turno,
                tipo=self.tipo,
                link=local_path_str,
                clave_materia=self.clave_materia
            )

            self.mensaje = f"Archivo '{file.name}' guardado correctamente"

        self.nombre = self.ciclo = self.turno = self.tipo = self.clave_materia = ""

    def eliminar_material(self, material_data: list):
        """Elimina un material usando sus datos únicos"""
        try:
            from Curso.DB.DBRepositorio import eliminar_material

            print(f"=== DEBUG ELIMINAR ===")
            print(f"Datos recibidos: {material_data}")

            if len(material_data) >= 6:  # Ahora esperamos 6 elementos
                resultado = eliminar_material(
                    material_data[0],  # nombre
                    material_data[1],  # ciclo
                    material_data[2],  # turno
                    material_data[3],  # tipo
                    material_data[5]  # clave_materia (posición 5)
                )

                if resultado:
                    self.mensaje = f"Material '{material_data[0]}' eliminado correctamente"
                    print(f" Material eliminado exitosamente")
                    # Recargar resultados
                    if hasattr(MateriaState, 'recargar_resultados'):
                        MateriaState.recargar_resultados()
                    if hasattr(CarreraState, 'recargar_resultados'):
                        CarreraState.recargar_resultados()
                else:
                    self.mensaje = "Error: No se pudo encontrar el material para eliminar"
                    print(f" No se pudo eliminar - ¿Coinciden todos los campos?")
            else:
                self.mensaje = f"Error: Datos insuficientes. Recibidos {len(material_data)} elementos"
                print(f" Datos insuficientes: {material_data}")

        except Exception as e:
            self.mensaje = f"Error: {str(e)}"
            print(f" Error eliminando material: {e}")


    def cargar_materiales(self):
        """Carga la lista de materiales existentes"""
        try:
            from Curso.DB.DBRepositorio import obtener_materiales
            self.materiales_existentes = obtener_materiales()
            print(f"Cargados {len(self.materiales_existentes)} materiales")
        except Exception as e:
            print(f"Error al cargar materiales: {e}")
            self.mensaje = f"Error al cargar materiales: {e}"