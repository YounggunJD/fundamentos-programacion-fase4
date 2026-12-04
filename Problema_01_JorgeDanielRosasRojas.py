# ============================================================
# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación (213022)
# Problema 1: Nivel de compromiso de sesiones de clientes
# Estudiante: Jorge Daniel Rosas Rojas
# ============================================================

# ---------------------------------------------------------------
# PARÁMETROS QUE SE PUEDEN MODIFICAR
# ---------------------------------------------------------------
# Matriz: [ID del cliente, Duración de la sesión (segundos), Número de clics]
SESIONES = [
    ["C-1001", 240, 12],
    ["C-1002", 150, 6],
    ["C-1003", 45, 10],
    ["C-1004", 200, 2],
    ["C-1005", 180, 9],
    ["C-1006", 300, 8],
    ["C-1007", 60, 3],
    ["C-1008", 181, 9],
]

# Condiciones para clasificar como "Alto": duración > 180 y clics > 8
DURACION_ALTO = 180
CLICS_ALTO = 8

# Condiciones para clasificar como "Bajo": duración < 60 o clics < 3
DURACION_BAJO = 60
CLICS_BAJO = 3
# ---------------------------------------------------------------


def clasificar_compromiso(duracion, clics):
    """Clasifica el compromiso de una sesión según su duración y sus clics.

    Alto:  duración > DURACION_ALTO  y  clics > CLICS_ALTO
    Bajo:  duración < DURACION_BAJO  o   clics < CLICS_BAJO
    Medio: cualquier otro caso
    """
    if duracion > DURACION_ALTO and clics > CLICS_ALTO:
        return "Alto"
    elif duracion < DURACION_BAJO or clics < CLICS_BAJO:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz):
    """Recorre la matriz y muestra el ID de cada cliente con su clasificación.

    Si una fila está incompleta o tiene datos inválidos, se muestra un aviso
    y se continúa con la siguiente. Devuelve el conteo por clasificación.
    """
    conteo = {"Alto": 0, "Medio": 0, "Bajo": 0}

    print(f"{'ID Cliente':<15}{'Compromiso'}")
    print("-" * 25)
    for sesion in matriz:
        try:
            id_cliente = sesion[0]
            duracion = float(sesion[1])
            clics = float(sesion[2])
            if duracion < 0 or clics < 0:
                raise ValueError("valores negativos")
        except (IndexError, TypeError, ValueError):
            print(f"{'(fila omitida)':<15}datos inválidos: {sesion}")
            continue

        clasificacion = clasificar_compromiso(duracion, clics)
        conteo[clasificacion] += 1
        print(f"{id_cliente:<15}{clasificacion}")

    print("-" * 25)
    print(f"Alto: {conteo['Alto']} | Medio: {conteo['Medio']} | Bajo: {conteo['Bajo']}")
    return conteo


if __name__ == "__main__":
    generar_informe(SESIONES)
