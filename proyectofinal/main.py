import flet as ft
from database import cargar_clics, guardar_clics

def main(page: ft.Page):
    page.title = "Clicker Pro max 100 porciento ultra turbo max bla bla bla"
    page.window_width = 400
    page.window_height = 450
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"

    # --- LÓGICA INICIAL ---
    page.contador = cargar_clics()
    
    # Texto del contador con un color inicial
    texto_display = ft.Text(value=str(page.contador), size=60, weight="bold")

    # --- ACTUALIZAR COLOR ---
    def actualizar_estilo():
        # Si el usuario llega a 10 o más, el número se pone verde
        if page.contador >= 10:
            texto_display.color = "green"
        else:
            texto_display.color = "black"

    # --- FUNCIÓN DE SUMAR ---
    def sumar(e):
        page.contador += 1
        texto_display.value = str(page.contador)
        actualizar_estilo() # Llamamos a la nueva función
        guardar_clics(page.contador)
        page.update()

    # --- REINICIAR ---
    def reiniciar(e):
        page.contador = 0
        texto_display.value = "0"
        actualizar_estilo()
        guardar_clics(0)
        page.update()

    # --- INTERFAZ ---
    # Usamos 'content' en los botones para que no te de el error anterior
    boton_sumar = ft.ElevatedButton(
        content=ft.Text("SUMAR +1", size=20),
        on_click=sumar,
        width=200
    )

    boton_reset = ft.TextButton(
        content=ft.Text("Reiniciar contador", color="red"),
        on_click=reiniciar
    )

    # Llamamos al estilo inicial por si ya había datos guardados
    actualizar_estilo()

    page.add(
        ft.Text("MI CLICKER MEJORADO", size=15, weight="bold"),
        texto_display,
        ft.Divider(height=20, color="transparent"), # Un espacio en blanco
        boton_sumar,
        boton_reset
    )

if __name__ == "__main__":
    ft.app(target=main)