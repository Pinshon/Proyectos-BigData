#Crea una copia de esta lista sin usar copy(), usando slicing [:].
#Crea otra copia usando el método copy().
#Imprime ambas copias y verifica que sean iguales a la original.
productos_vendidos = [105, 101, 103, 102, 104, 101, 105, 103]
copia_slicing = productos_vendidos[:]
copia_metodo = productos_vendidos.copy()

print("Copia usando slicing:", copia_slicing)
print("Copia usando copy():", copia_metodo)
print("Original:", productos_vendidos)

# Verificar que las copias sean iguales a la original
print("¿Copia slicing es igual a la original?", copia_slicing == productos_vendidos)
print("¿Copia método copy es igual a la original?", copia_metodo == productos_vendidos)

#Calcula la suma total de los precios.
#Encuentra el precio más alto y el más bajo de la lista.
#Calcula el promedio de los precios.
#Imprime los resultados.
precios = [25.50, 12.75, 18.90, 9.99, 22.30, 12.75, 25.50, 18.90]
# Calcular la suma total de los precios
suma_total = sum(precios)

# Encontrar el precio más alto y el más bajo de la lista
precio_maximo = max(precios)
precio_minimo = min(precios)

# Calcular el promedio de los precios
promedio_precios = suma_total / len(precios)

# Imprimir los resultados
print("Suma total de los precios:", suma_total)
print("Precio más alto:", precio_maximo)
print("Precio más bajo:", precio_minimo)
print("Promedio de los precios:", promedio_precios)

#Convierte esta lista de listas en un diccionario, donde la clave sea el nombre y el valor sea la ciudad.
#Imprime el diccionario resultante.
clientes = [
    ["Juan", "Madrid"],
    ["Ana", "Barcelona"],
    ["Luis", "Sevilla"],
    ["Marta", "Valencia"]
]
# Convertir la lista de listas en un diccionario
clientes_dict = {nombre: ciudad for nombre, ciudad in clientes}

# Imprimir el diccionario resultante
print("Diccionario de clientes:", clientes_dict)

#Utiliza comprensión de listas para generar una lista de nombres completos.
#Imprime la lista resultante.
nombres = ["Laura", "Carlos", "Ana", "Miguel"]
apellidos = ["Martínez", "González", "Ruiz", "López"]
# Generar una lista de nombres completos usando comprensión de listas
nombres_completos = [f"{nombre} {apellido}" for nombre, apellido in zip(nombres, apellidos)]

# Imprimir la lista resultante
print("Lista de nombres completos:", nombres_completos)

#Agrega un nuevo producto al diccionario con la clave 106 y valor "Webcam".
#Modifica el nombre del producto 104 a "Auriculares Bluetooth".
#Verifica si la clave 103 (Monitor) existe en el diccionario e imprime un mensaje.
#Itera sobre el diccionario y muestra cada clave y su valor.

productos = {
    101: "Teclado",
    102: "Mouse",
    103: "Monitor",
    104: "Auriculares",
    105: "Impresora"
}
# Agregar un nuevo producto al diccionario
productos[106] = "Webcam"

# Modificar el nombre del producto 104
productos[104] = "Auriculares Bluetooth"

# Verificar si la clave 103 existe en el diccionario
if 103 in productos:
    print("La clave 103 (Monitor) existe en el diccionario.")

# Iterar sobre el diccionario y mostrar cada clave y su valor
for clave, valor in productos.items():
    print(f"Clave: {clave}, Valor: {valor}")

sucursal_1 = {"ciudad": "Madrid", "empleados": 30}
sucursal_2 = {"empleados": 35, "año_apertura": 2010}

#Combina ambos diccionarios utilizando:

#    El método update()
#    El operador **
#    Comprensión de diccionarios

#Imprime cada uno y analiza qué sucede con la clave "empleados".
# Combinar los diccionarios usando el método update()
sucursal_1_update = sucursal_1.copy()
sucursal_1_update.update(sucursal_2)
print("Combinación usando update():", sucursal_1_update)

# Combinar los diccionarios usando el operador **
sucursal_1_operator = {**sucursal_1, **sucursal_2}
print("Combinación usando **:", sucursal_1_operator)

# Combinar los diccionarios usando comprensión de diccionarios
sucursal_1_comprehension = {k: v for d in (sucursal_1, sucursal_2) for k, v in d.items()}
print("Combinación usando comprensión de diccionarios:", sucursal_1_comprehension)

# Analizar qué sucede con la clave "empleados"
print("Valor de 'empleados' en update():", sucursal_1_update.get("empleados"))
print("Valor de 'empleados' en **:", sucursal_1_operator.get("empleados"))
print("Valor de 'empleados' en comprensión de diccionarios:", sucursal_1_comprehension.get("empleados"))

productos = {
    101: "Teclado",
    102: "Mouse",
    103: "Monitor",
    104: "Auriculares Bluetooth",
    105: "Impresora",
    106: "Webcam"
}

#Elimina el producto con clave 103 (Monitor) usando del y muestra el diccionario.
#Luego, elimina el producto con clave 106 (Webcam) usando pop() y muestra también el valor eliminado.
#Finalmente, vacía el diccionario usando clear() y muestra su estado.
# Eliminar el producto con clave 103 usando del
del productos[103]
print("Diccionario después de eliminar clave 103:", productos)

# Eliminar el producto con clave 106 usando pop() y mostrar el valor eliminado
valor_eliminado = productos.pop(106)
print("Valor eliminado (clave 106):", valor_eliminado)
print("Diccionario después de eliminar clave 106:", productos)

# Vaciar el diccionario usando clear()
productos.clear()
print("Diccionario después de usar clear():", productos)


#Crea una función llamada diccionario_a_tuplas(diccionario), que convierta un diccionario en una lista de tuplas con pares (clave, valor).
#Aplica esta función al diccionario de productos antes de eliminar elementos y muestra el resultado.
# Función para convertir un diccionario en una lista de tuplas
def diccionario_a_tuplas(diccionario):
    return list(diccionario.items())

# Aplicar la función al diccionario de productos antes de eliminar elementos
productos_tuplas = diccionario_a_tuplas(productos)
print("Diccionario convertido a lista de tuplas:", productos_tuplas)

#Crea un diccionario vacío llamado conteo_ventas.
#Recorre la lista ventas con un bucle for y cuenta cuántas veces se vendió cada producto.
#Guarda los resultados en el diccionario (clave: ID del producto, valor: cantidad de veces vendido).
#Imprime el diccionario final.
ventas = [105, 101, 103, 102, 104, 101, 105, 103, 102, 104, 101, 105, 105]
# Crear un diccionario vacío para contar las ventas
conteo_ventas = {}

# Recorrer la lista ventas y contar las ocurrencias de cada producto
for producto in ventas:
    if producto in conteo_ventas:
        conteo_ventas[producto] += 1
    else:
        conteo_ventas[producto] = 1

# Imprimir el diccionario final
print("Conteo de ventas por producto:", conteo_ventas)

#Utiliza un bucle for para filtrar los productos con precio mayor a $50.
#Guarda los productos filtrados en una nueva lista productos_caros.
#Imprime la lista resultante.
precios_productos = {
    "Teclado": 25.50,
    "Mouse": 12.75,
    "Monitor": 180.99,
    "Auriculares": 35.00,
    "Impresora": 120.00,
    "Webcam": 45.99
}
# Filtrar los productos con precio mayor a $50
productos_caros = [producto for producto, precio in precios_productos.items() if precio > 50]

# Imprimir la lista resultante
print("Productos con precio mayor a $50:", productos_caros)

#Calcula la suma total de las ventas usando un ciclo for.
#Usa también la función sum() para comparar el resultado.
#Imprime ambos valores.
ventas_mensuales = {
    "Enero": 1200,
    "Febrero": 1450,
    "Marzo": 980,
    "Abril": 2200,
    "Mayo": 1780
}
# Calcular la suma total de las ventas usando un ciclo for
suma_ventas_for = 0
for venta in ventas_mensuales.values():
    suma_ventas_for += venta

# Calcular la suma total de las ventas usando la función sum()
suma_ventas_sum = sum(ventas_mensuales.values())

# Imprimir ambos valores
print("Suma total de las ventas usando ciclo for:", suma_ventas_for)
print("Suma total de las ventas usando sum():", suma_ventas_sum)

#Pide al usuario que ingrese un ID de cliente (input()).
#Utiliza un ciclo while para repetir la solicitud hasta que el usuario ingrese "salir".
#Si el ID ingresado existe en el diccionario, muestra el nombre del cliente.
#Si no existe, imprime "Cliente no encontrado" y vuelve a pedir el ID.
clientes = {
    "001": "Juan Pérez",
    "002": "Ana García",
    "003": "Luis Rodríguez",
    "004": "Marta López"
}
while True:
    id_cliente = input("Ingrese el ID del cliente (o escriba 'salir' para terminar): ")
    if id_cliente.lower() == "salir":
        break
    if id_cliente in clientes:
        print(f"Nombre del cliente: {clientes[id_cliente]}")
    else:
        print("Cliente no encontrado.")

#Crea un diccionario vacío llamado inventario.
#Utiliza un bucle while para permitir al usuario agregar productos al inventario.
#En cada iteración:

#    Pide el nombre del producto y su cantidad con input().
#    Guarda la información en inventario (clave: nombre, valor: cantidad).
#    Si el usuario ingresa "salir", termina el ciclo.

#Imprime el inventario final.
# Crear un diccionario vacío llamado inventario
    inventario = {}

# Utilizar un bucle while para agregar productos al inventario
    while True:
        nombre_producto = input("Ingrese el nombre del producto (o escriba 'salir' para terminar): ")
        if nombre_producto.lower() == "salir":
            break
        cantidad = int(input(f"Ingrese la cantidad de {nombre_producto}: "))
        inventario[nombre_producto] = cantidad

# Imprimir el inventario final
    print("Inventario final:", inventario)

#Utiliza zip() para combinarlas en un diccionario productos_precios.
#Imprime el diccionario resultante.
productos = ["Teclado", "Mouse", "Monitor", "Auriculares", "Impresora"]
precios = [25.50, 12.75, 180.99, 35.00, 120.00]
# Combinar las listas de productos y precios en un diccionario usando zip()
productos_precios = dict(zip(productos, precios))

# Imprimir el diccionario resultante
print("Diccionario de productos y precios:", productos_precios)

#Usa enumerate() para recorrer la lista y mostrar cada producto con su índice.
productos = ["Teclado", "Mouse", "Monitor", "Auriculares", "Impresora"]
# Usar enumerate() para recorrer la lista y mostrar cada producto con su índice
for indice, producto in enumerate(productos):
    print(f"Índice: {indice}, Producto: {producto}")

#Utiliza list comprehension para crear una lista con los nombres de los productos que cuestan más de $50.
#Imprime la lista.
productos_precios = {
    "Teclado": 25.50,
    "Mouse": 12.75,
    "Monitor": 180.99,
    "Auriculares": 35.00,
    "Impresora": 120.00
}
# Crear una lista con los nombres de los productos que cuestan más de $50 usando list comprehension
productos_caros = [producto for producto, precio in productos_precios.items() if precio > 50]

# Imprimir la lista
print("Productos que cuestan más de $50:", productos_caros)

#Crea una función buscar_producto(productos, nombre) que:

#    Reciba un diccionario productos con nombres y precios.
#    Reciba un nombre a buscar.
#    Retorne el precio si el producto existe o "Producto no encontrado" si no existe.

#Prueba la función con productos_precios.
# Función para buscar un producto en el diccionario
def buscar_producto(productos, nombre):
    return productos.get(nombre, "Producto no encontrado")

# Probar la función con productos_precios
nombre_producto = input("Ingrese el nombre del producto a buscar: ")
resultado = buscar_producto(productos_precios, nombre_producto)
print(f"Resultado de la búsqueda: {resultado}")

#Crea una función productos_por_precio(productos, min_precio, max_precio) que:

#    Reciba un diccionario productos con nombres y precios.
#    Filtre y devuelva los productos cuyo precio esté entre min_precio y max_precio.

#Prueba la función con valores de $20 a $100.
# Función para filtrar productos por rango de precio
def productos_por_precio(productos, min_precio, max_precio):
    return {nombre: precio for nombre, precio in productos.items() if min_precio <= precio <= max_precio}

# Probar la función con valores de $20 a $100
productos_filtrados = productos_por_precio(productos_precios, 20, 100)
print("Productos con precio entre $20 y $100:", productos_filtrados)

#Crea una función producto_extremos(productos), que:

#    Reciba un diccionario productos con nombres y precios.
#    Devuelva el producto más caro y el más barato.

#Prueba la función con productos_precios.
# Función para encontrar el producto más caro y el más barato
def producto_extremos(productos):
    if not productos:
        return "El diccionario está vacío", "El diccionario está vacío"
    producto_mas_caro = max(productos, key=productos.get)
    producto_mas_barato = min(productos, key=productos.get)
    return producto_mas_caro, producto_mas_barato

# Probar la función con productos_precios
producto_caro, producto_barato = producto_extremos(productos_precios)
print(f"Producto más caro: {producto_caro}, Precio: {productos_precios[producto_caro]}")
print(f"Producto más barato: {producto_barato}, Precio: {productos_precios[producto_barato]}")

# Diccionario con datos
datos = {
    "a": 10,
    "b": 20,
    "c": 30,
    "d": 40
}

# Usar un ciclo for para sumar los valores del diccionario
suma = 0
for clave, valor in datos.items():
    suma += valor

print(f"La suma de los valores es: {suma}")

