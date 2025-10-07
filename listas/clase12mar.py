#nombres = ["Ana", "Luis", "María", "Carlos", "Sofía"]
#edades = {
#    "Ana": 45,
#    "Luis": 50,
#    "María": 20,
#    "Carlos": 18,
#    "Sofía": 16
#relaciones = {
#    "Ana": "Madre",
#    "Luis": "Padre",
#    "María": "Hija",
#    "Carlos": "Hijo",
#    "Sofía": "Hija"
#claves_nombres = nombres
#claves_edades = edades.keys()
#claves_relaciones = relaciones.keys()
#valores_edades = edades.values()
#valores_relaciones = relaciones.values()
#for nombre in nombres:
#    edad = edades.get(nombre)
#    relacion = relaciones.get(nombre)
#    print(f"Nombre: {nombre}, Edad: {edad}, Parentesco: {relacion}")

#datos_usuario  = {}

#nombre = input("Ingrese su nombre: ")
#edad = input("Ingrese su edad: ")
#direccion = input("Ingrese su dirección: ")
#telefono = input("Ingrese su número de teléfono: ")

#datos_usuario["Nombre"] = nombre
#datos_usuario["Edad"] = edad
#datos_usuario["Dirección"] = direccion
#datos_usuario["Teléfono"] = telefono

#print("\nDatos guardados:")
#print(f"{datos_usuario['Nombre']} tiene {datos_usuario['Edad']} años y vive en {datos_usuario['Dirección']}. Su número de teléfono es {datos_usuario['Teléfono']}.")

#precios_frutas = {
    #"manzana": 3.5,
    #"banana": 2.0,
    #"naranja": 4.0,
    #"pera": 3.0
#}

#fruta = input("Ingrese el nombre de la fruta: ").lower()
#kilos = float(input("Ingrese el número de kilos: "))

#if fruta in precios_frutas:
 #   precio_total = precios_frutas[fruta] * kilos
  #  print(f"El precio de {kilos} kilos de {fruta} es ${precio_total:.2f}.")
#else:
#    print(f"Lo siento, no tenemos {fruta} en el diccionario de precios.")
#DICCIONARIO QUE CADA QUE SE AÑADE UN ELEMENTO SE IMPRIME EL DICCIONARIO
#datos_persona = {}

#nombre = input("Ingrese nombre: ")
#datos_persona["Nombre"] = nombre
#print(datos_persona)

#edad = input("Ingrese edad: ")
#datos_persona["Edad"] = edad
#print(datos_persona)

#sexo = input("Ingrese su sexo: ")
#datos_persona["Sexo"] = sexo
#print(datos_persona)

#telefono = input("Ingrese su teléfono: ")
#datos_persona["Teléfono"] = telefono
#print(datos_persona)

#correo = input("Ingrese correo electrónico: ")
#datos_persona["Correo"] = correo
#print(datos_persona)

cesta_compras = {}
total = 0

while True:
    articulo = input("Ingrese el nombre del artículo (o 'terminar' para finalizar): ").lower()
    if articulo == 'terminar':
        break
    precio = float(input(f"Ingrese el precio de {articulo}: "))
    cesta_compras[articulo] = precio
    total += precio

print("\nCesta de compras:")
for articulo, precio in cesta_compras.items():
    print(f"{articulo}: ${precio:.2f}")

print(f"\nTotal a pagar: ${total:.2f}")