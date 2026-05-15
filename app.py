"""
========================================
TIENDA DE MAQUILLAJE - APP PRINCIPAL
========================================

Este archivo controla el menú principal
del sistema.

Funciones del programa:
1. Ver catálogo
2. Agregar productos al carrito
3. Ver carrito
4. Guardar compra
5. Ver historial de ventas
6. Salir

Autor: Tu Nombre
"""

# Importación de funciones y variables
from catalogo import ver_maquillajes
from carrito import agregar_maquillaje, ver_carrito, carrito
from ventas import guardar_venta, ver_ventas


# Ciclo principal del sistema
while True:

    print("\n==== TIENDA DE MAQUILLAJE ====")
    print("1. Ver catálogo")
    print("2. Agregar producto")
    print("3. Ver carrito")
    print("4. Guardar compra")
    print("5. Ver historial de ventas")
    print("6. Salir")

    opcion = input("Seleccione una opción: ")

    # Mostrar catálogo
    if opcion == "1":
        ver_maquillajes()

    # Agregar productos
    elif opcion == "2":
        agregar_maquillaje()

    # Mostrar carrito
    elif opcion == "3":
        ver_carrito()

    # Guardar compra
    elif opcion == "4":
        guardar_venta(carrito)
        print("Compra registrada correctamente")

    # Mostrar historial
    elif opcion == "5":
        ver_ventas()

    # Salir del programa
    elif opcion == "6":
        print("Gracias por visitar la tienda")
        break

    # Opción incorrecta
    else:
        print("Opción inválida")