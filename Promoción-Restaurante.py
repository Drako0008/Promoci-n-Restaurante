# Nombre: Daniel Santiago Rojas Bolívar 
# Programa: Fundamentos De Programación 
# Código fuente: autoría propia 
# ============================================


# Constantes
DESCUENTO = 0.15
PRECIO_MINIMO = 30000

# Productos (Matriz)
productos = [
    ["Hamburguesa", "Comida", 25000],
    ["Pizza", "Comida", 38000],
    ["Gaseosa", "Bebida", 6000],
    ["Lasaña", "Comida", 35000],
    ["Helado", "Postre", 32000],
    ["Jugo Natural", "Bebida", 8500]
]


# Función 
def calcular_precio(categoria, precio, categoria_objetivo):
    """
    Calcula el precio final de un producto.
    Aplica un descuento del 15 % si el producto
    pertenece a la categoría seleccionada y su
    precio supera los $30.000.
    """

    if categoria.lower() == categoria_objetivo.lower() and precio > PRECIO_MINIMO:
        precio_final = precio * (1 - DESCUENTO)
        promocion = "Sí"
    else:
        precio_final = precio
        promocion = "No"

    return precio_final, promocion


# Programa 

print("=" * 90)
print("             SISTEMA DE PROMOCIONES DEL RESTAURANTE")
print("=" * 90)

print("\nCategorías disponibles")
print("1. Comida")
print("2. Bebida")
print("3. Postre")

opcion = input("\nSeleccione una categoría (1-3): ")

if opcion == "1":
    categoria_objetivo = "Comida"
elif opcion == "2":
    categoria_objetivo = "Bebida"
elif opcion == "3":
    categoria_objetivo = "Postre"
else:
    print("\nOpción inválida.")
    print("Se seleccionará la categoría 'Comida'.")
    categoria_objetivo = "Comida"

print("\nCategoría seleccionada :", categoria_objetivo)
print("Descuento aplicado     : 15%")
print(f"Precio mínimo requerido: ${PRECIO_MINIMO:,}")

print("\n")

print("=" * 90)
print("{:<18} {:<12} {:>15} {:>15} {:>15}".format(
    "Producto",
    "Categoría",
    "Precio Base",
    "Precio Final",
    "Promoción"
))
print("-" * 90)

# Contadores
con_promocion = 0
sin_promocion = 0

# Recorrido de la matriz
for producto in productos:

    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]

    precio_final, promocion = calcular_precio(
        categoria,
        precio,
        categoria_objetivo
    )

    if promocion == "Sí":
        con_promocion += 1
    else:
        sin_promocion += 1

    print("{:<18} {:<12} ${:>13,.0f} ${:>13,.0f} {:>15}".format(
        nombre,
        categoria,
        precio,
        precio_final,
        promocion
    ))

print("=" * 90)

print("\nDATOS DE LA PROMOCIÓN")
print("-" * 30)
print("Categoría seleccionada :", categoria_objetivo)
print("Productos con promoción:", con_promocion)
print("Productos sin promoción:", sin_promocion)

print("\nFin del reporte.")
