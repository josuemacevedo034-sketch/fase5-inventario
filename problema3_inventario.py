"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programacion (213022)
Fase 5 - Evaluacion Final POA
Problema 3: Reabastecimiento de inventario

Descripcion:
Dada una matriz de inventario con el formato
[Codigo del articulo, Nombre del articulo, Stock actual, Stock minimo requerido]
el programa determina la cantidad exacta que se debe pedir de cada articulo.
"""


# ---------------------------------------------------------------
# MODULO (FUNCION): calcula la cantidad exacta a pedir
# ---------------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Recibe el stock actual y el stock minimo requerido de un articulo
    y devuelve la cantidad que se debe solicitar.

    - Si stock_actual < stock_minimo  -> stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo -> 0
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# ---------------------------------------------------------------
# DATOS INICIALES: matriz con 6 articulos
# Formato por fila: [Codigo, Nombre, Stock actual, Stock minimo]
# ---------------------------------------------------------------
inventario = [
    ["A001", "Teclado",        15, 20],
    ["A002", "Mouse",          40, 25],
    ["A003", "Monitor",         5, 12],
    ["A004", "Cable HDMI",     30, 30],
    ["A005", "Memoria USB",     8, 15],
    ["A006", "Disco duro",     22, 10],
]


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
print("=" * 50)
print("   INFORME DE REABASTECIMIENTO DE INVENTARIO")
print("=" * 50)
print(f"{'Articulo':<20}{'Cantidad a pedir':>20}")
print("-" * 50)

total_articulos_a_pedir = 0

# Estructura de repeticion: se recorre cada fila (articulo) de la matriz
for fila in inventario:
    codigo = fila[0]
    nombre = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]

    # Se usa la funcion para obtener la cantidad exacta a pedir
    cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    print(f"{nombre:<20}{cantidad:>20}")

    if cantidad > 0:
        total_articulos_a_pedir += 1

print("-" * 50)
print(f"Articulos que requieren reabastecimiento: {total_articulos_a_pedir} de {len(inventario)}")
