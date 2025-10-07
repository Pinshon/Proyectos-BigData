def calculadora():
    operaciones = {
        '1': ('Suma', lambda a, b: a + b),
        '2': ('Resta', lambda a, b: a - b),
        '3': ('Multiplicación', lambda a, b: a * b),
        '4': ('División', lambda a, b: a / b if b != 0 else "Error: División por cero")
    }

    print("Seleccione la operación:")
    for key, (nombre, _) in operaciones.items():
        print(f"{key}. {nombre}")

    opcion = input("Ingrese su opción (1/2/3/4): ")

    if opcion in operaciones:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))
        _, operacion = operaciones[opcion]
        print(f"Resultado: {operacion(num1, num2)}")
    else:
        print("Opción no válida")

if __name__ == "__main__":
    calculadora()
    while True:
        calculadora()
        continuar = input("¿Desea realizar otra operación? (s/n): ").lower()
        if continuar != 's':
            print("Gracias por usar la calculadora.")
            break

# Solicitar la edad del usuario
edad = int(input("¿Cuál es tu edad? "))

# Determinar el costo de la entrada según la edad
if edad >= 0 and edad <= 4:
    print("Entras gratis a la feria.")
elif edad > 4 and edad <= 15:
    print("El costo de la entrada es de 45.")
else:
    print("El costo de la entrada es de 150.")
#ciclo for 
palabra ='hola'
for letter in palabra:
    print(letter)

#romper blucle for 
parapalabra ='hola'
for letter in palabra:
    if letter =='t':
        print(letter)

        #rango de numeros 
        for i in range(3):
            print(i)

            for i in range(1,6,2):
                print(i)
#bucles anidados
for i in range(1, 10):
    for j in range(1,10):
        result=i*j
#while 
valor = 1
while valor <=4:
    print(valor)
    valor +=1
#romper bucle while
num =20
while num >=0:
    print(num)
    if num % 3==0:
        break
    num -=1

