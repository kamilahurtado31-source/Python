"""
========================================
CATÁLOGO DE PRODUCTOS
========================================

Este módulo almacena los productos
de maquillaje disponibles y muestra
el catálogo en pantalla.
"""

# Lista de productos disponibles
productos_maquillaje = [

    {"nombre": "Labial Mate", "precio": 18000},
    {"nombre": "Base Líquida", "precio": 35000},
    {"nombre": "Sombras Nude", "precio": 27000},
    {"nombre": "Delineador", "precio": 12000},
    {"nombre": "Rubor", "precio": 15000}

]


def ver_maquillajes():
    """
    Función que muestra todos los productos
    disponibles en el catálogo.
    """

    print("\n--- PRODUCTOS DISPONIBLES ---")

    # Recorrer lista de productos
    for i, producto in enumerate(productos_maquillaje):

        print(f"{i+1}. {producto['nombre']} - ${producto['precio']}")