

figuras = {"cuadrado (c)": "c", "triangulo (t)": "t", "circulo (o)": "o", "rectangulo (r)": "r", "salir (s)": "s"}
figura = input("Ingrese la figura que desea calcular el area: ")
if figura == "c":
    lado = float(input("Ingrese el lado del cuadrado: "))
    area = lado * lado
    print(f"El area del cuadrado es: {area}")
elif figura == "t":
    base = float(input("Ingrese la base del triangulo: "))
    altura = float(input("Ingrese la altura del triangulo: "))
    area = (base * altura) / 2
    print(f"El area del triangulo es: {area}")
elif figura == "o": 
    radio = float(input("Ingrese el radio del circulo: "))
    area = 3.1416 * radio ** 2
    print(f"El area del circulo es: {area}")
elif figura == "r":
    base = float(input("Ingrese la base del rectangulo: "))
    altura = float(input("Ingrese la altura del rectangulo: "))
    area = base * altura
    print(f"El area del rectangulo es: {area}")
elif figura == "s": 
    print("Hasta luego")

menu = {"arroz con pollo (a)": 10, "tallarines rojos (t)": 12, "lomo saltado (l)": 15, "seco de res (s)": 20, "salir (s)": 0}

pedido = input("Ingrese el plato que desea pedir: ")
if pedido == "a":
    print(f"El precio del plato es: {menu['arroz con pollo (a)']}")
elif pedido == "t":
    print(f"El precio del plato es: {menu['tallarines rojos (t)']}")
elif pedido == "l":
    print(f"El precio del plato es: {menu['lomo saltado (l)']}")
elif pedido == "s":
    print("Hasta luego")
    suma = 0
for clave, valor in menu.items():
    suma += valor

print(f"La suma de los valores es: {suma}")






 

