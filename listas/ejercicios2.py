# Solicitar la edad del usuario
edad = int(input("¿Cuál es tu edad? "))

# Determinar el costo de la entrada según la edad
if edad >= 0 and edad <= 4:
    print("Entras gratis a la feria.")
elif edad > 4 and edad <= 15:
    print("El costo de la entrada es de 45.")
else:
    print("El costo de la entrada es de 150.")

