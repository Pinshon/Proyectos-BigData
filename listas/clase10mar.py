#copias con listas 

lista_original = [1, 2, 3, 4, 5]
# Copia de la lista sin usar copy
lista_copia_sin_copy = lista_original[:]

print("Lista copia sin usar copy:", lista_copia_sin_copy)
# Copia de la lista
lista_copia = lista_original.copy()

print("Lista original:", lista_original)
print("Lista copia:", lista_copia)

# Copia de la lista sin usar copy
lista_copia_sin_copy = lista_original[:]

print("Lista copia sin usar copy:", lista_copia_sin_copy)

#Funciones matematicas con listas 
# Lista para la función sum
lista_sum = [10, 20, 30, 40, 50]
print("Suma de lista_sum:", sum(lista_sum))

# Lista para la función max
lista_max = [3, 6, 2, 8, 4]
print("Máximo de lista_max:", max(lista_max))

# Lsta para la función min
lista_min = [7, 1, 9, 3, 5]
print("Mínimo de lista_min:", min(lista_min))

#Listas de listas 
nombres = ["Juan", "Ana", "Luis", "Marta"]
apellidos = ["Pérez", "García", "Rodríguez", "López"]

# Unir las listas de nombres y apellidos
nombres_apellidos = [f"{nombre} {apellido}" for nombre, apellido in zip(nombres, apellidos)]

print("Lista de nombres y apellidos:", nombres_apellidos)

#DICCIONARIOS 
# Crear diccionarios
diccionario_vacio = {}

rae = {
    'bifronte': 'de dos frentes o dos caras',
    'anarcoide': 'Que tiende al desorden',
    'montuvio': 'Campesino de la costa'
}
#se usa para no tener que utilizar comillas o llaves 
persona = dict(
    name='Guido',
    surname='Van Rossum',
    job='Python creator'
)

# Lista de cadenas de texto
lista_cadenas = ["uno", "dos", "tres", "cuatro"]

# Generar un diccionario a partir de la lista de cadenas de texto
diccionario_cadenas = {i: cadena for i, cadena in enumerate(lista_cadenas)}

print("Diccionario generado a partir de la lista de cadenas:", diccionario_cadenas)

# Tupla de cadenas de texto
tupla_cadenas = ("cinco", "seis", "siete", "ocho")

# Diccionario a partir de la tupla de cadenas de texto
diccionario_tupla = {i: cadena for i, cadena in enumerate(tupla_cadenas)}

print("Diccionario generado a partir de la tupla de cadenas:", diccionario_tupla)
# Lista de listas
lista_de_listas = [["nombre", "Juan"], ["edad", 30], ["ciudad", "Madrid"]]

# Diccionario a partir de la lista de listas
diccionario_de_listas = {item[0]: item[1] for item in lista_de_listas}

print("Diccionario a partir de la lista de listas:", diccionario_de_listas)

# Obtener el valor de la clave 'bifronte' del diccionario rae
valor_bifronte = rae.get('bifronte')
print("Valor de 'bifronte' en el diccionario rae:", valor_bifronte)

# Obtener el valor de la clave 'bifronte' del diccionario rae usando corchetes
valor_bifronte_corchetes = rae['bifronte']
print("Valor de 'bifronte' en el diccionario rae usando corchetes:", valor_bifronte_corchetes)

# Añadir una nueva entrada al diccionario rae
rae['enjuiciar'] = 'Someter una cuestion a examen, discusion o juicio'

# Imprimir el diccionario rae actualizado
print("Diccionario rae actualizado:", rae)
# Reemplazar el valor de la clave 'enjuiciar' en el diccionario rae
rae['enjuiciar'] = 'Evaluar o juzgar algo detenidamente'

# Imprimir el diccionario rae actualizado
print("Diccionario rae actualizado con nuevo valor para 'enjuiciar':", rae)

# Verificar si una clave está en el diccionario rae y realizar una operación
clave_a_verificar = 'anarcoide'
print(clave_a_verificar in rae)

# Obtener todas las claves del diccionario rae
claves_rae = rae.keys()
print("Claves del diccionario rae:", list(claves_rae))

# Obtener todos los valores del diccionario rae
valores_rae = rae.values()
print("Valores del diccionario rae:", list(valores_rae))

# Obtener todos los items del diccionario rae
items_rae = rae.items()
print("Items del diccionario rae:", list(items_rae))

# Obtener la longitud del diccionario rae
longitud_rae = len(rae)
print("Longitud del diccionario rae:", longitud_rae)

# Iterar sobre las claves del diccionario rae
print("Claves del diccionario rae:")
for clave in rae.keys():
    print(clave)

# Iterar sobre los valores del diccionario rae
print("Valores del diccionario rae:")
for valor in rae.values():
    print(valor)

# Iterar sobre los items del diccionario rae
print("Items del diccionario rae:")
for clave, valor in rae.items():
    print(f"{clave}: {valor}")

    # Combinar dos diccionarios usando el método update
    diccionario1 = {'a': 1, 'b': 2}
    diccionario2 = {'b': 3, 'c': 4}

    # Usando update
    diccionario_combinado_update = diccionario1.copy()
    diccionario_combinado_update.update(diccionario2)
    print("Diccionario combinado usando update:", diccionario_combinado_update)

    # Combinar dos diccionarios usando el operador **
    diccionario_combinado_operador = {**diccionario1, **diccionario2}
    print("Diccionario combinado usando el operador **:", diccionario_combinado_operador)

    # Combinar dos diccionarios usando dict comprehension
    diccionario_combinado_comprehension = {k: v for d in (diccionario1, diccionario2) for k, v in d.items()}
    print("Diccionario combinado usando dict comprehension:", diccionario_combinado_comprehension)

    # Borrar un elemento del diccionario rae por su clave usando del
    clave_a_borrar = 'anarcoide'
    if clave_a_borrar in rae:
        del rae[clave_a_borrar]
        print(f"Elemento con clave '{clave_a_borrar}' borrado del diccionario rae usando del.")
    else:
        print(f"Clave '{clave_a_borrar}' no encontrada en el diccionario rae.")

    # Imprimir el diccionario rae actualizado
    print("Diccionario rae después de borrar un elemento usando del:", rae)

    # Borrar un elemento del diccionario rae por su clave usando pop
    clave_a_borrar = 'montuvio'
    valor_borrado = rae.pop(clave_a_borrar, None)
    if valor_borrado:
        print(f"Elemento con clave '{clave_a_borrar}' y valor '{valor_borrado}' borrado del diccionario rae usando pop.")
    else:
        print(f"Clave '{clave_a_borrar}' no encontrada en el diccionario rae.")

    # Imprimir el diccionario rae actualizado
    print("Diccionario rae después de borrar un elemento usando pop:", rae)

    # Borrar todos los elementos del diccionario rae usando clear
    rae.clear()
    print("Diccionario rae después de borrar todos los elementos usando clear:", rae)

    