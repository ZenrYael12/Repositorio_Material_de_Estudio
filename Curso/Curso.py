import reflex as rx
from Curso.components.navbar import navbar
from Curso.views.footer.footer import footer
from Curso.DB.CarreraState import CarreraState
from Curso.DB.MateriaState import MateriaState
from Curso.DB.MateriasTablaState import MateriasTablaState
from Curso.DB.MaterialesState import MaterialesState
from Curso.DB.RegistroUsuarioState import RegistroUsuarioState
from Curso.DB.AccesoUsuarioState import AccesoUsuarioState
from Curso.DB.RegistroAdministradorState import RegistroAdministradorState
from Curso.DB.AccesoAdministradorState import AccesoAdministradorState


def index() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                rx.heading("Ingenieria de Software", size="7", color="blue", margin_bottom="2em"),

                # Cuadro de botones principales
                rx.box(
                    rx.vstack(
                        rx.button(
                            "Registrarse",
                            on_click=rx.redirect("/areaRegistro"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="blue",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkblue"}
                        ),
                        rx.button(
                            "Acceder",
                            on_click=rx.redirect("/areaAcceso"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="green",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkgreen"}
                        ),
                        rx.button(
                            "Buscar Materiales",
                            on_click=rx.redirect("/buscarMaterial"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="purple",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkpurple"}
                        ),
                        rx.button(
                            "Subir Material",
                            on_click=rx.redirect("/subirMaterial"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="orange",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkorange"}
                        ),
                        spacing="4",  # Cambiado de "1em" a 4
                        align_items="center"  # Cambiado de align a align_items
                    ),
                    background="white",
                    padding="2em",
                    border_radius="15px",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)",
                    border="1px solid #e2e8f0"
                ),
                spacing="4",  # Cambiado de "1.5em" a 4
                align_items="center"  # Cambiado de align a align_items
            ),
            margin="3em auto",
            max_width="600px"
        ),
        footer(),
        background_color="#f5f5f5",
        min_height="100vh",
        width="100%"
    )


def buscarMaterial() -> rx.Component:
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                rx.box(
                    rx.vstack(
                        rx.heading("Opciones de Búsqueda", size="4", color="black", margin_bottom="1em"),
                        rx.button(
                            "Buscar por Materia",
                            on_click=rx.redirect("/buscarPorMateria"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="blue",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkblue"}
                        ),
                        rx.button(
                            "Buscar por Carrera",
                            on_click=rx.redirect("/buscarPorCarrera"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="green",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkgreen"}
                        ),
                        spacing="4",  # Cambiado a número
                        align_items="center"  # Cambiado a align_items
                    ),
                    background="white",
                    padding="2em",
                    border_radius="15px",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)",
                    border="1px solid #e2e8f0"
                ),
                spacing="4",  # Cambiado a número
                align_items="center"  # Cambiado a align_items
            ),
            margin="3em auto",
            max_width="600px"
        ),
        footer(),
        background_color="#f5f5f5",
        min_height="100vh",
        width="100%"
    )


def buscarPorMateria() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            rx.text("Buscar por Materia", font_size="2em", color="black"),
            rx.cond(
                MateriaState.materia_nombre_seleccionada,
                rx.text(f"Materia seleccionada: {MateriaState.materia_nombre_seleccionada}",
                        color="blue", font_weight="bold"),
                rx.text("Selecciona una materia", color="gray")
            ),
            rx.hstack(
                rx.select(
                    items=[
                        "1268 - Ingles III",
                        "2645 - Inteligencia Artificial",
                        "2817 - Probabilidad I"
                    ],
                    placeholder="Selecciona una materia",
                    value=rx.cond(
                        MateriaState.materia_seleccionada,
                        f"{MateriaState.materia_seleccionada} - {MateriaState.materia_nombre_seleccionada}",
                        ""
                    ),
                    on_change=MateriaState.seleccionar_materia,
                    width="400px"
                ),
                margin_y="20px"
            ),
            rx.cond(
                MateriaState.resultados,
                rx.box(
                    rx.text("Resultados:", font_weight="bold", margin_bottom="10px", color="black"),
                    rx.vstack(
                        rx.foreach(
                            MateriaState.resultados,
                            lambda row, index: rx.hstack(
                                rx.text(row[0], width="18%", color="black"),  # nombre
                                rx.text(row[1], width="10%", color="black"),  # ciclo
                                rx.text(row[2], width="10%", color="black"),  # turno
                                rx.text(row[3], width="10%", color="black"),  # tipo
                                rx.link("Ver", href=row[4], is_external=True, color="blue", width="8%"),

                                # Botón para añadir/eliminar de favoritos (USUARIOS) o ✓ Aceptado (ADMIN)
                                rx.cond(
                                    AccesoAdministradorState.admin_logueado,
                                    # Administrador logueado - Mostrar botón de aceptado CLICKEABLE
                                    rx.button(
                                        "✓ Aceptado",
                                        on_click=lambda: AccesoAdministradorState.material_aceptado([
                                            row[0], row[1], row[2], row[3], row[4], row[5]
                                        ]),
                                        background_color="green",
                                        color="white",
                                        width="12%",
                                        size="1",
                                        _hover={"background_color": "darkgreen"}
                                    ),
                                    # Usuario normal o no logueado - MANTENER la lógica original
                                    rx.cond(
                                        AccesoUsuarioState.clave_usuario != "",
                                        # Usuario logueado - verificar si es favorito
                                        rx.cond(
                                            # Esto no funciona bien en Reflex, usaremos siempre "☆ Añadir" por ahora
                                            False,  # Temporal - siempre muestra añadir
                                            # Ya es favorito
                                            rx.button(
                                                "★ Quitar",
                                                on_click=lambda: AccesoUsuarioState.eliminar_de_favoritos_valor(row[5]),
                                                value=row[5],
                                                background_color="gold",
                                                color="black",
                                                width="12%",
                                                size="1"
                                            ),
                                            # No es favorito
                                            rx.button(
                                                "☆ Añadir",
                                                on_click=lambda: AccesoUsuarioState.agregar_a_favoritos_valor(row[5]),
                                                value=row[5],
                                                background_color="gray",
                                                color="white",
                                                width="12%",
                                                size="1"
                                            )
                                        ),
                                        # Usuario NO logueado
                                        rx.button(
                                            "☆ Añadir",
                                            on_click=rx.redirect("/areaAccederUsuario"),
                                            background_color="gray",
                                            color="white",
                                            width="12%",
                                            size="1"
                                        )
                                    )
                                ),

                                # Botón de eliminar (SOLO PARA ADMINISTRADORES)
                                rx.cond(
                                    AccesoAdministradorState.admin_logueado,
                                    rx.button(
                                        "Eliminar",
                                        on_click=MaterialesState.eliminar_material([
                                            row[0], row[1], row[2], row[3], "", row[5]
                                        ]),
                                        background_color="red",
                                        color="white",
                                        width="12%",
                                        size="1"
                                    ),
                                    rx.box(width="12%")  # Espacio vacío si no es admin
                                ),

                                spacing="3",
                                border="1px solid #ccc",
                                padding="5px",
                                align="center"
                            )
                        )
                    ),
                ),
                rx.cond(
                    MateriaState.materia_seleccionada,
                    rx.text("No hay materiales para esta materia.", color="black"),
                    rx.text("Selecciona una materia para ver los materiales.", color="black")
                )
            ),
            # Mostrar mensaje de favoritos (USUARIOS) o aceptación (ADMIN)
            rx.box(
                # Mostrar mensaje del administrador si existe
                rx.cond(
                    AccesoAdministradorState.mensaje != "",
                    rx.box(
                        rx.text(
                            AccesoAdministradorState.mensaje,
                            color="green",
                            font_weight="bold",
                            font_size="1.1em"
                        ),
                        background="#e8f5e8",
                        padding="15px",
                        border_radius="8px",
                        border="2px solid #4caf50",
                        width="100%",
                        max_width="600px"
                    ),
                    None
                ),

                # Mostrar mensaje del usuario si existe
                rx.cond(
                    AccesoUsuarioState.mensaje != "",
                    rx.box(
                        rx.text(
                            AccesoUsuarioState.mensaje,
                            color="green",
                            font_weight="bold",
                            font_size="1.1em"
                        ),
                        background="#e8f5e8",
                        padding="15px",
                        border_radius="8px",
                        border="2px solid #4caf50",
                        width="100%",
                        max_width="600px"
                    ),
                    None
                ),

                spacing="3",
                align_items="center",
                margin_top="20px"
            ),
            spacing="4"
        ),
        footer(),
        on_mount=MateriaState.on_load,
        padding="20px",
        background_color="white",
        min_height="100vh",
        width="100%"
    )

def buscarPorCarrera() -> rx.Component:
    return rx.box(
        navbar(),
        rx.vstack(
            rx.text("Buscar por Carrera", font_size="2em", color="black"),
            rx.cond(
                CarreraState.carrera_nombre_seleccionada,
                rx.text(f"Carrera seleccionada: {CarreraState.carrera_nombre_seleccionada}",
                        color="blue", font_weight="bold"),
                rx.text("Selecciona una carrera", color="gray")
            ),
            rx.hstack(
                rx.select(
                    items=[
                        "IS - Ingenieria en Software",
                        "MM - Modelacion Matematica"
                    ],
                    placeholder="Selecciona una carrera",
                    value=rx.cond(
                        CarreraState.carrera_seleccionada,
                        f"{CarreraState.carrera_seleccionada} - {CarreraState.carrera_nombre_seleccionada}",
                        ""
                    ),
                    on_change=CarreraState.seleccionar_carrera,
                    width="400px"
                ),
                margin_y="20px"
            ),
            rx.cond(
                CarreraState.resultados,
                rx.box(
                    rx.text("Resultados:", font_weight="bold", margin_bottom="10px", color="black"),
                    rx.vstack(
                        rx.foreach(
                            CarreraState.resultados,
                            lambda row, index: rx.hstack(
                                rx.text(row[0], width="18%", color="black"),  # nombre
                                rx.text(row[1], width="10%", color="black"),  # ciclo
                                rx.text(row[2], width="10%", color="black"),  # turno
                                rx.text(row[3], width="10%", color="black"),  # tipo
                                rx.link("Ver", href=row[4], is_external=True, color="blue", width="8%"),

                                # Botón para añadir/eliminar de favoritos (USUARIOS) o ✓ Aceptado (ADMIN)
                                rx.cond(
                                    AccesoAdministradorState.admin_logueado,
                                    # Administrador logueado - Mostrar botón de aceptado CLICKEABLE
                                    rx.button(
                                        "✓ Aceptado",
                                        on_click=lambda: AccesoAdministradorState.material_aceptado([
                                            row[0], row[1], row[2], row[3], row[4], row[5]
                                        ]),
                                        background_color="green",
                                        color="white",
                                        width="12%",
                                        size="1",
                                        _hover={"background_color": "darkgreen"}
                                    ),
                                    # Usuario normal o no logueado - MANTENER la lógica original
                                    rx.cond(
                                        AccesoUsuarioState.clave_usuario != "",
                                        # Usuario logueado - verificar si es favorito
                                        rx.cond(
                                            # Esto no funciona bien en Reflex, usaremos siempre "☆ Añadir" por ahora
                                            False,  # Temporal - siempre muestra añadir
                                            # Ya es favorito
                                            rx.button(
                                                "★ Quitar",
                                                on_click=lambda: AccesoUsuarioState.eliminar_de_favoritos_valor(row[5]),
                                                value=row[5],
                                                background_color="gold",
                                                color="black",
                                                width="12%",
                                                size="1"
                                            ),
                                            # No es favorito
                                            rx.button(
                                                "☆ Añadir",
                                                on_click=lambda: AccesoUsuarioState.agregar_a_favoritos_valor(row[5]),
                                                value=row[5],
                                                background_color="gray",
                                                color="white",
                                                width="12%",
                                                size="1"
                                            )
                                        ),
                                        # Usuario NO logueado
                                        rx.button(
                                            "☆ Añadir",
                                            on_click=rx.redirect("/areaAccederUsuario"),
                                            background_color="gray",
                                            color="white",
                                            width="12%",
                                            size="1"
                                        )
                                    )
                                ),

                                # Botón de eliminar (SOLO PARA ADMINISTRADORES)
                                rx.cond(
                                    AccesoAdministradorState.admin_logueado,
                                    rx.button(
                                        "Eliminar",
                                        on_click=MaterialesState.eliminar_material([
                                            row[0], row[1], row[2], row[3], "", row[5]
                                        ]),
                                        background_color="red",
                                        color="white",
                                        width="12%",
                                        size="1"
                                    ),
                                    rx.box(width="12%")  # Espacio vacío si no es admin
                                ),

                                spacing="3",
                                border="1px solid #ccc",
                                padding="5px",
                                align="center"
                            )
                        )
                    ),
                ),
                rx.cond(
                    CarreraState.carrera_seleccionada,
                    rx.text("No hay materiales para esta carrera.", color="black"),
                    rx.text("Selecciona una carrera para ver los materiales.", color="black")
                )
            ),
            # Mostrar mensaje de favoritos (USUARIOS) o aceptación (ADMIN)
            rx.box(
                # Mostrar mensaje del administrador si existe
                rx.cond(
                    AccesoAdministradorState.mensaje != "",
                    rx.box(
                        rx.text(
                            AccesoAdministradorState.mensaje,
                            color="green",
                            font_weight="bold",
                            font_size="1.1em"
                        ),
                        background="#e8f5e8",
                        padding="15px",
                        border_radius="8px",
                        border="2px solid #4caf50",
                        width="100%",
                        max_width="600px"
                    ),
                    None
                ),

                # Mostrar mensaje del usuario si existe
                rx.cond(
                    AccesoUsuarioState.mensaje != "",
                    rx.box(
                        rx.text(
                            AccesoUsuarioState.mensaje,
                            color="green",
                            font_weight="bold",
                            font_size="1.1em"
                        ),
                        background="#e8f5e8",
                        padding="15px",
                        border_radius="8px",
                        border="2px solid #4caf50",
                        width="100%",
                        max_width="600px"
                    ),
                    None
                ),

                spacing="3",
                align_items="center",
                margin_top="20px"
            ),
            spacing="4"
        ),
        footer(),
        on_mount=CarreraState.on_load,
        padding="20px",
        background_color="white",
        min_height="100vh",
        width="100%"
    )

def subirMaterial():
    return rx.box(
        navbar(),
        rx.hstack(
            rx.box(
                rx.heading("Materias disponibles", color="black"),
                rx.hstack(
                    rx.box("Nombre", style={"width": "50%", "fontWeight": "bold"}, color="black"),
                    rx.box("Clave", style={"width": "50%", "fontWeight": "bold"}, color="black"),
                    spacing="4",
                    padding_bottom="0.5em",
                    border_bottom="2px solid black"
                ),
                rx.foreach(
                    MateriasTablaState.materias_con_clave,
                    lambda row: rx.hstack(
                        rx.box(row[0], style={"width": "50%"}, color="black"),
                        rx.box(row[1], style={"width": "50%"}, color="black"),
                        spacing="4",
                        padding_y="0.25em",
                        border_bottom="1px solid #ccc"
                    )
                )
            ),
            rx.vstack(
                rx.heading("Formulario de materiales", color="black"),
                rx.input(placeholder="Nombre", value=MaterialesState.nombre,
                         on_change=MaterialesState.actualizar_nombre,
                         style={"color": "black", "::placeholder": {"color": "blue"}}),
                rx.input(placeholder="Ciclo", value=MaterialesState.ciclo, on_change=MaterialesState.actualizar_ciclo,
                         color="black"),
                rx.select(["Matutino", "Vespertino"], placeholder="Selecciona el turno", value=MaterialesState.turno,
                          on_change=MaterialesState.actualizar_turno, color="black"),
                rx.select(["PDF", "Archivo Editable", "Codigo", "Comprimido .zip/.rar"],
                          placeholder="Selecciona el tipo de archivo", value=MaterialesState.tipo,
                          on_change=MaterialesState.actualizar_tipo, color="black"),
                rx.input(placeholder="Clave de materia", value=MaterialesState.clave_materia,
                         on_change=MaterialesState.actualizar_clave_materia, color="black"),
                rx.upload(
                    rx.button("Subir archivo"),
                    id="upload",
                    multiple=False,
                    on_drop=MaterialesState.handle_upload(rx.upload_files("upload"))
                ),
                rx.text(MaterialesState.mensaje, color="black"),
                padding="2em",
                spacing="4",
                align="start",
                width="50%",
            )
        ),
        footer(),
        on_mount=MateriasTablaState.on_load,
        padding="20px",
        background_color="white"
    )


def areaRegistro():
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                rx.box(
                    rx.vstack(
                        rx.heading("Tipos de Registro", size="4", color="black", margin_bottom="1em"),
                        rx.button(
                            "Registrar Usuario",
                            on_click=rx.redirect("/registrarUsuario"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="blue",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkblue"}
                        ),
                        rx.button(
                            "Registrar Administrador",
                            on_click=rx.redirect("/registrarAdministrador"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="purple",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkpurple"}
                        ),
                        spacing="4",  # Cambiado a número
                        align_items="center"  # Cambiado a align_items
                    ),
                    background="white",
                    padding="2em",
                    border_radius="15px",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)",
                    border="1px solid #e2e8f0"
                ),
                spacing="4",  # Cambiado a número
                align_items="center"  # Cambiado a align_items
            ),
            margin="3em auto",
            max_width="600px"
        ),
        footer(),
        background_color="#f5f5f5",
        min_height="100vh",
        width="100%"
    )


def areaAcceso():
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                rx.box(
                    rx.vstack(
                        rx.heading("Tipos de Acceso", size="4", color="black", margin_bottom="1em"),
                        rx.button(
                            "Acceder como Usuario",
                            on_click=rx.redirect("/areaAccederUsuario"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="blue",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkblue"}
                        ),
                        rx.button(
                            "Acceder como Administrador",
                            on_click=rx.redirect("/areaAccederAdministrador"),
                            width="300px",
                            height="50px",
                            font_size="1.2em",
                            background_color="green",
                            color="white",
                            border_radius="10px",
                            _hover={"background_color": "darkgreen"}
                        ),
                        spacing="4",  # Cambiado a número
                        align_items="center"  # Cambiado a align_items
                    ),
                    background="white",
                    padding="2em",
                    border_radius="15px",
                    box_shadow="0 4px 6px -1px rgba(0, 0, 0, 0.1), 0 2px 4px -1px rgba(0, 0, 0, 0.06)",
                    border="1px solid #e2e8f0"
                ),
                spacing="4",  # Cambiado a número
                align_items="center"  # Cambiado a align_items
            ),
            margin="3em auto",
            max_width="600px"
        ),
        footer(),
        background_color="#f5f5f5",
        min_height="100vh",
        width="100%"
    )


def areaAccederUsuario():
    return rx.box(
        navbar(),
        rx.vstack(
            rx.heading("Formulario de acceso usuario", color="black"),
            rx.input(
                placeholder="Correo",
                color="black",
                on_change=AccesoUsuarioState.actualizar_correo
            ),
            rx.input(
                placeholder="Contraseña",
                type_="password",
                color="black",
                on_change=AccesoUsuarioState.actualizar_contrasenia
            ),
            rx.button(
                "Acceder como Usuario",
                on_click=AccesoUsuarioState.acceder,
                width = "300px",
                height = "40px",
                font_size = "1.2em",
                background_color = "blue",
                color = "white",
                border_radius = "8px"
            ),
            rx.text(AccesoUsuarioState.mensaje, color="green"),
            max_width="600px",
            margin="60px"
        ),
        footer(),
        padding="20px",
        background_color="white",
        min_height="100vh",
        width="100%"
    )


def vistaFavoritos():
    return rx.box(
        navbar(),
        rx.center(
            rx.vstack(
                rx.heading("Tus materias favoritas", size="5", color="blue", margin_bottom="1em"),

                rx.cond(
                    AccesoUsuarioState.usuario_logueado,
                    rx.vstack(
                        rx.text(f"Usuario: {AccesoUsuarioState.usuario_actual.get('nombre', '')}",
                                color="gray", font_size="0.9em"),

                        rx.cond(
                            AccesoUsuarioState.favoritos,
                            rx.box(
                                rx.text("Materiales favoritos:", font_weight="bold",
                                        margin_bottom="10px", color="black"),
                                rx.vstack(
                                    rx.foreach(
                                        AccesoUsuarioState.favoritos,
                                        lambda row: rx.hstack(
                                            rx.text(row[0], width="25%", color="black"),
                                            rx.text(row[1], width="15%", color="black"),
                                            rx.text(row[2], width="15%", color="black"),
                                            rx.text(row[3], width="15%", color="black"),
                                            rx.link("Ver", href=row[4], is_external=True,
                                                    color="blue", width="10%"),
                                            rx.button(
                                                "✕ Quitar",
                                                on_click=lambda: AccesoUsuarioState.eliminar_de_favoritos_valor(row[5]),
                                                background_color="red",
                                                color="white",
                                                width="20%",
                                                size="1"
                                            ),
                                            spacing="4",
                                            border="1px solid #ccc",
                                            padding="8px",
                                            border_radius="8px",
                                            background_color="#f9f9f9",
                                            align="center"
                                        )
                                    )
                                ),
                                width="100%",
                            ),
                            rx.box(
                                rx.text("No tienes materiales favoritos aún.", color="gray"),
                                rx.text("Busca materiales y añádelos a favoritos usando el botón ☆",
                                        color="gray", font_size="0.9em"),
                                rx.button(
                                    "Buscar materiales",
                                    on_click=rx.redirect("/buscarMaterial"),
                                    margin_top="1em"
                                ),
                                padding="2em",
                                background="#f9f9f9",
                                border_radius="10px",
                                text_align="center"
                            )
                        ),
                        spacing="4",
                    ),
                    rx.box(
                        rx.text("Debes iniciar sesión para ver tus favoritos", color="red"),
                        rx.button(
                            "Iniciar sesión",
                            on_click=rx.redirect("/areaAccederUsuario"),
                            margin_top="1em"
                        ),
                        padding="2em",
                        background="#f9f9f9",
                        border_radius="10px",
                        text_align="center"
                    )
                ),
                spacing="4",
                align_items="center",
                width="90%",
                max_width="1000px"
            ),
            padding="2em"
        ),
        footer(),
        on_mount=AccesoUsuarioState.cargar_favoritos,
        padding="20px",
        background_color="#f5f5f5",
        min_height="100vh",
        width="100%"
    )


def registrarUsuario():
    return rx.box(
        navbar(),
        rx.vstack(
            rx.heading("Formulario de registro usuario", color="black"),
            rx.input(placeholder="Nombre", on_change=RegistroUsuarioState.actualizar_nombre, color="black"),
            rx.input(placeholder="Correo", on_change=RegistroUsuarioState.actualizar_correo, color="black"),
            rx.input(placeholder="Contraseña", type_="password", on_change=RegistroUsuarioState.actualizar_contrasenia,
                     color="black", type="password"),
            rx.button("Registrar Usuario", on_click=RegistroUsuarioState.registrar,
                      width="300px",
                      height="40px",
                      font_size="1.2em",
                      background_color="red",
                      color="white",
                      border_radius="8px"),
            rx.text(RegistroUsuarioState.mensaje, color="green"),
            max_width="600px",
            margin="60px",
        ),
        footer(),
        padding="20px",
        background_color="white",
        min_height="100vh",
        width="100%"
    )


def registrarAdministrador():
    return rx.box(
        navbar(),
        rx.vstack(
            rx.heading("Formulario de registro Administrador", color="black"),
            rx.input(placeholder="nombre", on_change=RegistroAdministradorState.actualizar_nombre, color="black"),
            rx.input(placeholder="Correo", on_change=RegistroAdministradorState.actualizar_correo, color="black"),
            rx.input(placeholder="Matricula Profesional", color="black"),
            rx.input(placeholder="Contraseña", on_change=RegistroAdministradorState.actualizar_contrasenia,
                     color="black", type="password"),
            rx.button("Registrar Administrador", on_click=RegistroAdministradorState.registrar,
                      width="300px",
                      height="40px",
                      font_size="1.2em",
                      background_color="red",
                      color="white",
                      border_radius="8px"),
            rx.text(RegistroAdministradorState.mensaje, color="green"),
            max_width="600px",
            margin="60px"
        ),
        footer(),
        padding="20px",
        background_color="white",
        min_height="100vh",
        width="100%"
    )


def areaAccederAdministrador():
    return rx.box(
        navbar(),
        rx.vstack(
            rx.heading("Formulario de acceso Administrador", color="black"),
            rx.input(placeholder="Correo", color="black", on_change=AccesoAdministradorState.actualizar_correo),
            rx.input(placeholder="Contraseña", type_="password", color="black",
                     on_change=AccesoAdministradorState.actualizar_contrasenia),
            rx.button("Acceder como Administrador", on_click=AccesoAdministradorState.acceder,
                      width="300px",
                      height="40px",
                      font_size="1.2em",
                      background_color="red",
                      color="white",
                      border_radius="8px"),
            rx.text(AccesoAdministradorState.mensaje, color="green"),
            max_width="600px",
            margin="60px"
        ),
        footer(),
        padding="20px",
        background_color="white",
        min_height="100vh",
        width="100%"
    )


app = rx.App()
app.add_page(index, title="Repositorio UACM")
app.add_page(buscarMaterial, route="/buscarMaterial", title="Buscar Material")
app.add_page(buscarPorMateria, route="/buscarPorMateria", title="Buscar Material")
app.add_page(buscarPorCarrera, route="/buscarPorCarrera", title="Buscar Material")
app.add_page(subirMaterial, route="/subirMaterial", title="subir Material")
app.add_page(areaRegistro, route="/areaRegistro", title="Area Registro")
app.add_page(areaAcceso, route="/areaAcceso", title="Area Acceso")
app.add_page(registrarUsuario, route="/registrarUsuario", title="Registrar Usuario")
app.add_page(areaAccederUsuario, route="/areaAccederUsuario", title="Acceder Usuario")
app.add_page(registrarAdministrador, route="/registrarAdministrador", title="Registrar Administrador")
app.add_page(areaAccederAdministrador, route="/areaAccederAdministrador", title="Acceder Administrador")
app.add_page(vistaFavoritos, route="/vistaFavoritos", title="Usuario Favoritos")