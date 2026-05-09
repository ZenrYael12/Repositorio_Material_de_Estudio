import reflex as rx 

def footer() -> rx.Component:
	return rx.box(
        rx.text(
            "Proyecto realizado por estudiantes de la Universidad Autónoma de la Ciudad de México",
            color="black",
        ),
        position="fixed",
        bottom="0",
        width="100%",
        padding="1em",
        background_color="white",
        text_align="center",
        border_top="1px solid #ccc",
        z_index="10"
    )