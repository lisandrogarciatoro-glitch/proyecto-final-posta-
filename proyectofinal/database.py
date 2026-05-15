def cargar_clics():
    try:
        # Intentamos leer el archivo
        with open("clicks.txt", "r") as f:
            return int(f.read())
    except:
        # Si el archivo no existe o está vacío, devolvemos 0
        return 0

def guardar_clics(valor):
    # Escribimos el número actual en el archivo
    with open("clicks.txt", "w") as f:
        f.write(str(valor))