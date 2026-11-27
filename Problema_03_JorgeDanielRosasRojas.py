# Fundamentos de Programación (213022) - Fase 4
# Problema 3: Cálculo de salarios netos
# Estudiante: Jorge Daniel Rosas Rojas

# ---------------------------------------------------------------
# PARÁMETROS QUE SE PUEDEN MODIFICAR
# ---------------------------------------------------------------
# Cada empleado es un diccionario con nombre, horas y tarifa por hora.
# Puede agregar, quitar o cambiar empleados (las horas pueden ir como texto).
DATOS_EMPLEADOS = [
    {"nombre": "Ana García", "horas": 160, "tarifa": 15.5},
    {"nombre": "Luis Pérez", "horas": "150", "tarifa": 18.0},
    {"nombre": "Marta López", "horas": 165, "tarifa": 12.0},
]

TASA_DESCUENTO = 0.15   # descuento fijo del 15 %
SIMBOLO = "$"           # símbolo de moneda para el informe
# ---------------------------------------------------------------


def convertir_a_numero(valor, campo, nombre):
    """Convierte un dato a float y lanza ValueError si no es válido.

    Parámetros:
        valor: dato recibido (número o texto).
        campo: nombre del campo, solo para el mensaje de error.
        nombre: nombre del empleado, solo para el mensaje de error.
    """
    try:
        numero = float(valor)
    except (TypeError, ValueError):
        raise ValueError(f"{campo} de {nombre} no es un número válido: {valor!r}")
    if numero < 0:
        raise ValueError(f"{campo} de {nombre} tiene un valor negativo: {numero}")
    return numero


def calcular_bruto(horas, tarifa):
    """Calcula el salario bruto (horas por tarifa)."""
    return horas * tarifa


def calcular_neto(salario_bruto, tasa=TASA_DESCUENTO):
    """Calcula el salario neto restando el descuento al salario bruto."""
    descuento = salario_bruto * tasa
    return salario_bruto - descuento


def generar_informe(lista_empleados):
    """Imprime el informe de cada empleado y devuelve los totales.

    Si un empleado tiene datos inválidos se muestra el error y se
    continúa con el siguiente, así el programa no se detiene.
    """
    total_bruto = 0.0
    total_neto = 0.0
    procesados = 0

    print("=== INFORME DE SALARIOS ===")
    for empleado in lista_empleados:
        try:
            nombre = empleado["nombre"]
            horas = convertir_a_numero(empleado["horas"], "Las horas", nombre)
            tarifa = convertir_a_numero(empleado["tarifa"], "La tarifa", nombre)
        except KeyError as error:
            print(f"Empleado omitido: falta el dato {error}")
            continue
        except ValueError as error:
            print(f"Empleado omitido: {error}")
            continue

        salario_bruto = calcular_bruto(horas, tarifa)
        salario_neto = calcular_neto(salario_bruto)

        print(f"Informe de {nombre}: Salario Bruto: {SIMBOLO}{salario_bruto:.2f} | "
              f"Salario Neto: {SIMBOLO}{salario_neto:.2f}")

        total_bruto += salario_bruto
        total_neto += salario_neto
        procesados += 1

    print("---------------------------")
    print(f"Empleados procesados: {procesados}")
    print(f"Total bruto: {SIMBOLO}{total_bruto:.2f}")
    print(f"Total neto:  {SIMBOLO}{total_neto:.2f}")
    return total_bruto, total_neto


if __name__ == "__main__":
    generar_informe(DATOS_EMPLEADOS)
