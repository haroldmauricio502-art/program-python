# ============================================================
# Problema 3 - Auditoría de Inventario
# Curso: Fundamentos de Programación - Código: 213022
# Universidad Nacional Abierta y a Distancia - UNAD
# Fase 5 - Evaluación Final POA
# ============================================================


# -----------------------------------------------------------
# MÓDULO: calcular_pedido
# Determina la cantidad exacta a pedir para un artículo.
# Parámetros:
#   stock_actual  -- unidades disponibles actualmente
#   stock_minimo  -- umbral mínimo requerido
# Retorna:
#   Cantidad a pedir (int >= 0)
# -----------------------------------------------------------
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# -----------------------------------------------------------
# DATOS INICIALES: Matriz de inventario
# Formato: [Código Artículo, Nombre, Stock Actual, Stock Mínimo]
# -----------------------------------------------------------
inventario = [
    ['ART001', 'Tornillos M8',        30,  50],
    ['ART002', 'Pintura Blanca',     100,  80],
    ['ART003', 'Brochas 2"',           5,  15],
    ['ART004', 'Lija #100',           40,  40],
    ['ART005', 'Sellador Acrilico',    8,  25],
]


# -----------------------------------------------------------
# PROCESO PRINCIPAL: Recorrer la matriz y generar el informe
# -----------------------------------------------------------
print('=' * 55)
print('        INFORME DE AUDITORIA DE INVENTARIO')
print('=' * 55)
print(f"{'Articulo':<22} {'Cant. a Pedir':>14} {'Estado':>16}")
print('-' * 55)

for fila in inventario:
    codigo       = fila[0]
    nombre       = fila[1]
    stock_actual = fila[2]
    stock_minimo = fila[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    if cantidad_pedir > 0:
        estado = 'REPONER'
    else:
        estado = 'Stock OK'

    print(f"{nombre:<22} {cantidad_pedir:>14} {estado:>16}")

print('=' * 55)
print('Auditoria completada.')
