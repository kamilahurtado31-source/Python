#  Tienda de Maquillaje en Python

Aplicación de consola desarrollada en Python para gestionar una tienda de maquillaje.

El sistema permite:
- Ver catálogo de productos
- Agregar productos al carrito
- Ver compras realizadas
- Guardar ventas
- Consultar historial

---

# Estructura del proyecto

tienda-maquillaje/
│
├── app.py
├── catalogo.py
├── carrito.py
├── ventas.py
└── README.md
 Descripción de archivos
app.py

Archivo principal del sistema.

Controla:

Menú principal
Navegación del programa
Opciones del usuario
catalogo.py

Contiene los productos disponibles y la función para mostrar el catálogo.

Ejemplo:

productos_maquillaje = [
    {"nombre": "Labial Mate", "precio": 18000}
]
carrito.py

Administra el carrito de compras.

Funciones:

Agregar productos
Mostrar carrito
Calcular total
ventas.py

Guarda y muestra el historial de compras realizadas.

▶Cómo ejecutar el proyecto
Tener Python instalado
python --version
Ejecutar el programa
python app.py
Ejemplo de menú
 TIENDA DE MAQUILLAJE
1. Ver catálogo
2. Agregar producto
3. Ver carrito
4. Guardar compra
5. Ver historial
6. Salir
 Conceptos utilizados
Variables
Listas
Diccionarios
Funciones
Bucles
Condicionales
Programación modular
 
