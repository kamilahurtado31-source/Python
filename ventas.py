"""
========================================
HISTORIAL DE VENTAS
========================================

Este módulo almacena todas las compras
realizadas por el usuario.
"""

# Lista donde se guardan las ventas
ventas = []


def guardar_venta(carrito):
    """
    Guarda una copia del carrito
    dentro del historial de ventas.
    """

    ventas.append(carrito.copy())


def ver_ventas():
    """
    Muestra todas las compras realizadas.
    """

    print("\n--- HISTORIAL DE VENTAS ---")

    # Recorrer historial
    for compra in ventas:

        total = 0

        # Recorrer productos comprados
        for item in compra:

            subtotal = item["precio"] * item["cantidad"]

            total += subtotal

            print(f"{item['nombre']} x{item['cantidad']} = ${subtotal}")

        print(f"TOTAL COMPRA: ${total}")
        print("-----------------------")