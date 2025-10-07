
#asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
#for asignatura in asignaturas:
#    print(f"Yo estudio {asignatura}")

#asignaturas = ["Matemáticas", "Física", "Química", "Historia", "Lengua"]
#for asignatura in asignaturas:
 #   calificacion = float(input(f"Introduce la calificación para {asignatura}: "))
 #   if calificacion < 5:
  #      print(f"En {asignatura} has sacado {calificacion}. Has reprobado el curso.")
  #  else:
   #     print(f"En {asignatura} has sacado {calificacion}. Has aprobado el curso.")

#numeros = []
#for i in range(3):
#    numero = int(input(f"Introduce el número {i+1}: "))
#    numeros.append(numero)

#numeros.sort()
#print("Los números ordenados de menor a mayor son:", numeros)

#numeros = list(range(1, 11))
#numeros.sort(reverse=True)
#print("Los números ordenados de mayor a menor son:", numeros)
frase = input("Introduce una frase corta: ").lower()
vocales = "aeiou"
conteo_vocales = {vocal: frase.count(vocal) for vocal in vocales}
for vocal, conteo in conteo_vocales.items():
   print(f"La vocal '{vocal}' se repite {conteo} veces.") 
