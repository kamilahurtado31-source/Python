"""
========================================
CARRITO DE COMPRAS
========================================

Este módulo permite:
- Agregar productos
- Mostrar carrito
- Calcular totales
"""

# Importar productos del catálogo
from catalogo import productos_maquillaje


# Lista que almacena los productos seleccionados
carrito = []


def agregar_maquillaje():
    """
    Permite agregar productos al carrito.
    """

    print("\nSeleccione un producto:")

    # Mostrar productos disponibles
    for i, producto in enumerate(productos_maquillaje):

        print(f"{i+1}. {producto['nombre']} - ${producto['precio']}")

    # Solicitar selección
    opcion = int(input("Número del producto: ")) - 1
    cantidad = int(input("Cantidad: "))

    # Obtener producto seleccionado
    producto = productos_maquillaje[opcion]

    # Agregar producto al carrito
    carrito.append({

        "nombre": producto['nombre'],
        "precio": producto['precio'],
        "cantidad": cantidad

    })

    print("Producto agregado al carrito")


def ver_carrito():
    """
    Muestra todos los productos
    almacenados en el carrito.
    """

    print("\n--- CARRITO DE COMPRAS ---")

    total = 0

    # Recorrer carrito
    for item in carrito:

        subtotal = item["precio"] * item["cantidad"]

        total += subtotal

        print(f"{item['nombre']} x{item['cantidad']} = ${subtotal}")

    print(f"TOTAL A PAGAR: ${total}")