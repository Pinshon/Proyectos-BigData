
def elegir_pizza():
    pizzas = {
        "1": ("Vegetariana", ["pimiento", "Tofu",]),
        "2": ("No vegetariana", ["Peperoni", "Jamon", "Salmon", ])
        
    }

    print("¿Qué tipo de pizza te gustaría?")
    for key, (nombre, _) in pizzas.items():
        print(f"{key}. {nombre}")
    
    tipo_pizza = input("Elige una opción (1/2): ")

    if tipo_pizza not in pizzas:
        print("Opción no válida")
        return

    nombre_pizza, ingredientes = pizzas[tipo_pizza]

    print("Ingredientes disponibles:")
    for i, ingrediente in enumerate(ingredientes, 1):
        print(f"{i}. {ingrediente}")

    ingrediente_elegido = input("Elige un ingrediente (1/2...): ")
    try:
        ingrediente_elegido = ingredientes[int(ingrediente_elegido) - 1]
    except (IndexError, ValueError):
        print("Opción no válida")
        return

    print(f"Has elegido una pizza {nombre_pizza} con {ingrediente_elegido} Tomate y Mozarella")

elegir_pizza()

