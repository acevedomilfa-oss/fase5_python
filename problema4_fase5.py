# Milton Fabián Acevedo Suárez#
# Ingeniería de Sistemas 
# Grupo 213022 
# Codigo: Autoría Propia 

articulos = [
    [101, "Lapicero", 20, 10],
    [102, "Cuaderno", 5, 12],
    [103, "Carpeta", 8, 8],
    [104, "Resaltador", 3, 7],
    [105, "Borrador", 15, 5]
]

print("Listado de artículos con cantidad que debe ser solicitada:\n")
print(f"{'Código Artículo':<15} {'Nombre':<15} {'Stock Actual':<13} {'Stock Mínimo':<14} {'A Pedir':<8}")
print("-" * 70)
for codigo, nombre, stock_actual, stock_minimo in articulos:
    cantidad_pedir = max(0, stock_minimo - stock_actual)
    print(f"{codigo:<15} {nombre:<15} {stock_actual:<13} {stock_minimo:<14} {cantidad_pedir:<8}")
