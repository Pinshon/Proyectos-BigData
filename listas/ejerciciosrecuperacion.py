#1
num = float(input("Ingresa un número: "))
if num > 0:
    print("El número es positivo.")
elif num < 0:
    print("El número es negativo.")
else:
    print("El número es cero.")
#2
    texto = input("Ingresa una cadena de texto: ")
    texto_invertido = texto[::-1]
    print("La cadena invertida es:", texto_invertido)
#3 
cadena = input("Ingresa una cadena de texto: ")
vocales = "aeiouAEIOU"
contador = sum(1 for letra in cadena if letra in vocales)
print("El número de vocales en la cadena es:", contador)
#5
num_cuadrados = [i**2 for i in range(1, 11)]
print("Los primeros 10 números al cuadrado son:", num_cuadrados)
#6 
sum_impares = sum(i for i in range(1, 51) if i % 2 != 0)
print("La suma de todos los números impares entre 1 y 50 es:", sum_impares)

#9 
cadena = input("Ingresa una cadena de texto: ")
frecuencia = {}
for caracter in cadena:
    if caracter in frecuencia:
        frecuencia[caracter] += 1
    else:
        frecuencia[caracter] = 1
print("Frecuencia de cada caracter:", frecuencia)
#4
cadena = input("Ingresa una cadena de texto: ")
if not cadena.strip():
    print("La cadena está vacía.")
else:
    print("La cadena no está vacía.")

