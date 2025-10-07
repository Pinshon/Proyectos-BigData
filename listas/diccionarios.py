#lista y diccionarios 
#Suma de numeros con range y for 
n = int(input("Ingresa un número entero: "))
suma = 0
for i in range(1, n+1):
    suma += i
print("La suma de los números de 1 a", n, "es:", suma)

#Encontrar el Mayor Número en una Lista
lista = [3, 41, 12, 9, 74, 15]
mayor = lista[0]
for numero in lista:
    if numero > mayor:
        mayor = numero
print("El mayor número en la lista es:", mayor)
lista[0] #obetener el primer elemento de la lista
lista[::-1]#invertir la lista
lista.append(1) #agregar un elemento a la lista
#Tablas de multiplicar
num = int(input("Ingresa un número para ver su tabla de multiplicar: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
#Cuenta regresiva con while 
contador = 10
while contador > 0:
    print(contador)
    contador -= 1
print("¡Despegue!")
#Filtrado de Números Pares en una Lista
numeros = list(range(1, 21))
pares = []
for num in numeros:
    if num % 2 == 0:
        pares.append(num)
print("Números pares:", pares)
# Filtrado de Números Impares en una Lista
impares = []
for num in numeros:
    if num % 2 != 0:
        impares.append(num)
print("Números impares:", impares)
#Consulta de Notas con Diccionarios
notas = {
    "Ana": 85,
    "Luis": 92,
    "Carlos": 78,
    "Marta": 90
}

nombre = input("Ingresa el nombre del estudiante: ")
if nombre in notas:
    print(f"La nota de {nombre} es:", notas[nombre])
else:
    print("Estudiante no encontrado.")
#Contador de frecuencias de caracteres 
texto = input("Ingresa una cadena de texto: ")
frecuencia = {}

for char in texto:
    if char in frecuencia:
        frecuencia[char] += 1
    else:
        frecuencia[char] = 1

print("Frecuencia de caracteres:", frecuencia)
#convertir una cadena en una lista de caracteres
print(list('python'))
#convertir una lista en una cadena
shopping = ['auga', 'pan', 'leche']
print(shopping[0:3])
print(shopping[::-1])

#inventario de productos con diccionarios
inventario = {
    "manzanas": 10,
    "bananas": 15,
    "naranjas": 8
}
print("Inventario inicial:")
print(inventario)

producto = input("Ingresa el nombre del producto a actualizar: ").lower()
cantidad = int(input("Ingresa la cantidad a agregar: "))

if producto in inventario:
    inventario[producto] += cantidad
else:
    # Se agrega el producto al diccionario
    inventario.update({producto: cantidad})

print("Inventario actualizado:")
print(inventario)
#Diccionarios de traducción
traducciones = {
    "hello": "hola",
    "goodbye": "adiós",
    "please": "por favor",
    "thank you": "gracias"
}

palabra = input("Ingresa la palabra en inglés para traducir: ").lower()
traduccion = traducciones.get(palabra)

if traduccion:
    print("La traducción es:", traduccion)
else:
    print("Palabra no encontrada. Puedes agregarla al diccionario.")
    nueva_traduccion = input("Ingresa la traducción en español: ")
    traducciones[palabra] = nueva_traduccion
    print("Traducción agregada.")

print("Diccionario de traducciones:")
print(traducciones)

#Gestion de empleados 
empleados = {
    101: {"nombre": "Ana", "departamento": "Ventas"},
    102: {"nombre": "Luis", "departamento": "Marketing"},
    103: {"nombre": "Carlos", "departamento": "IT"}
}

print("Empleados actuales:")
for id_empleado, info in empleados.items():
    print(f"ID: {id_empleado}, Nombre: {info['nombre']}, Departamento: {info['departamento']}")

eliminar = int(input("Ingresa el ID del empleado a eliminar: "))
empleado_eliminado = empleados.pop(eliminar, None)
if empleado_eliminado:
    print("Empleado eliminado:", empleado_eliminado)
else:
    print("Empleado no encontrado.")

print("Empleados actualizados:")
print(empleados)
#Diccionarios anidados con estudiantes 
estudiantes = {
    "001": {"nombre": "María", "edad": 20, "nota": 85},
    "002": {"nombre": "Juan", "edad": 22, "nota": 90},
    "003": {"nombre": "Luisa", "edad": 19, "nota": 78}
}

print("Datos de estudiantes:")
for id_est, datos in estudiantes.items():
    print(f"ID: {id_est}, Nombre: {datos['nombre']}, Edad: {datos['edad']}, Nota: {datos['nota']}")

id_buscar = input("Ingresa el ID del estudiante para actualizar su nota: ")
if id_buscar in estudiantes:
    nueva_nota = int(input("Ingresa la nueva nota: "))
    estudiantes[id_buscar]["nota"] = nueva_nota
    print("Datos actualizados:", estudiantes[id_buscar])
else:
    print("Estudiante no encontrado.")
#Copiar y limpiar un diccionario
original = {"a": 1, "b": 2, "c": 3}
copia = original.copy()  # Se crea una copia del diccionario
print("Diccionario original:", original)
print("Copia del diccionario:", copia)

original.clear()  # Se limpia el diccionario original
print("Después de aplicar clear() en original:")
print("Diccionario original:", original)
print("Copia del diccionario:", copia)
