import reflex as rx
from pathlib import Path
from Curso.DB.CarreraState import CarreraState
from Curso.DB.DBRepositorio import insertRowMateriales
from Curso.DB.MateriaState import MateriaState

UPLOAD_FOLDER = Path("assets/uploads")
UPLOAD_FOLDER.mkdir(exist_ok=True)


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
        for file in files:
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