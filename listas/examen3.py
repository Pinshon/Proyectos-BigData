menu = {"arroz con pollo (a)": 10, "tallarines rojos (t)": 12, "lomo saltado (l)": 15, "seco de res (r)": 20, "salir (s)": 0}

pedido = input("Ingrese el plato que desea pedir: ")
if pedido == "a":
    print(f"El precio del plato es: {menu['arroz con pollo (a)']}")
elif pedido == "t":
    print(f"El precio del plato es: {menu['tallarines rojos (t)']}")
elif pedido == "l":
    print(f"El precio del plato es: {menu['lomo saltado (l)']}")
elif pedido == "s":
    print("Hasta luego")
    elif pedido == "r":
        print(f"El precio del plato es: {menu['seco de res (r)']}")
    total = 0
for clave, valor in menu.items():
    total += valor

print(f"La suma de los valores es: {total}")