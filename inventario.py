# ============================================================
# Fase 5 - Evaluación Final POA
# Fundamentos de Programación (213022) - UNAD
# Problema 3: Control de inventario y reabastecimiento
# Autor: David Fernando Torres Castañeda
# ============================================================

# Matriz de inventario (lista de listas).
# Formato de cada fila: [Código, Nombre, Stock actual, Stock mínimo]
inventario = [
    ["A001", "Teclado",      15, 10],   # stock de sobra
    ["A002", "Mouse",         4, 12],   # stock por debajo del mínimo
    ["A003", "Monitor",       7,  7],   # stock igual al mínimo
    ["A004", "Cable HDMI",    2, 20],   # stock muy por debajo del mínimo
    ["A005", "Memoria USB",  30, 25],   # stock de sobra
    ["A006", "Impresora",     0,  3],   # sin unidades
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad exacta que se debe pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual   # hay faltante
    else:
        return 0                             # no hace falta pedir


def mostrar_reporte(matriz):
    """Recorre la matriz y muestra el nombre y la cantidad a pedir."""
    print("=" * 40)
    print("     REPORTE DE REABASTECIMIENTO")
    print("=" * 40)
    print(f"{'Artículo':<20}{'Cantidad a pedir':>20}")
    print("-" * 40)

    for fila in matriz:
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"{nombre:<20}{cantidad:>20}")

    print("=" * 40)


# Programa principal
mostrar_reporte(inventario)
