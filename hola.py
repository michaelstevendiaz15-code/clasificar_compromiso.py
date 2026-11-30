"""Clasifica el nivel de compromiso de sesiones de clientes."""

# Cada fila tiene el formato: [ID del cliente, duración en segundos, clics]
sesiones = [
    [1001, 240, 12],
    [1002, 45, 5],
    [1003, 120, 2],
    [1004, 180, 8],
    [1005, 300, 4],
]


def clasificar_compromiso(duracion, clics):
    """Devuelve Alto, Bajo o Medio según la duración y los clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    if duracion < 60 or clics < 3:
        return "Bajo"
    return "Medio"


def mostrar_informe(datos):
    print("Informe de compromiso por sesión")
    print("ID del cliente | Clasificación")
    print("---------------|--------------")
    for id_cliente, duracion, clics in datos:
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<14} | {nivel}")


if __name__ == "__main__":
    mostrar_informe(sesiones)
