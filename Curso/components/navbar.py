import reflex as rx

navbar_style: dict[str, str] = {
    "width": "100%",
    "padding": "1em 1.15em",
    "justify_content": "space-between",
    "background": "red",
    "align_items": "center",
    "border_bottom": "1px solid rgba(46, 46, 46, 0.51)",
}

def navbar() -> rx.Component:
    return rx.hstack(
        rx.text(
            "Repositorio de Material de Estudio UACM",
            size="9",
            align="left",
            color="black",
            font_family="Helvetica",
        ),
        rx.image(src="/uacm_logo.png", width="150px")
    )

