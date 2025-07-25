# EJERCICIOS (for)
###

# Ejercicio 1: Imprimir números pares
# Imprime todos los números pares del 2 al 20 (inclusive) usando un bucle for.
print("\nEjercicio 1:")
# pares = [2,4,6,8,10,12,14,16,18,20]
# for par in pares:
    
#     print(par)
for numero in range(2, 21, 2):  # range(inicio, fin, paso)
  print(numero)

# Ejercicio 2: Calcular la media de una lista
# Dada la siguiente lista de números:
# numeros = [10, 20, 30, 40, 50]
# Calcula la media de los números usando un bucle for.
print("\nEjercicio 2:")

numeros = [10, 20, 30, 40, 50]
suma = 0

for numero in numeros:
  suma += numero
  media = suma / len(numeros)
print(f"La media es: {media}")


# Ejercicio 3: Buscar el máximo de una lista
# Dada la siguiente lista de números:
# numeros = [15, 5, 25, 10, 20]
# Encuentra el número máximo en la lista usando un bucle for.
print("\nEjercicio 3:")

numeros = [15, 5, 25, 10, 20]
maximo = numeros[0]

for n in numeros:
  if n > maximo:
    maximo = n
print("El numero maximo es:", maximo)
  

# Ejercicio 4: Filtrar cadenas por longitud
# Dada la siguiente lista de palabras:
# palabras = ["casa", "arbol", "sol", "elefante", "luna"]
# Crea una nueva lista que contenga solo las palabras con más de 5 letras
# usando un bucle for y list comprehension.
print("\nEjercicio 4:")

palabras = ["casa", "arbol", "sol", "elefante", "luna"]

palabras_largas = []
for palabra in palabras:
  if len(palabra) > 5:
    palabras_largas.append(palabra)

print(palabras_largas)



# Ejercicio 5: Contar palabras que empiezan con una letra
# Dada la siguiente lista de palabras:
# palabras = ["casa", "arbol", "sol", "elefante", "luna", "coche"]
# Pide al usuario que introduzca una letra.
# Cuenta cuántas palabras en la lista empiezan con esa letra (sin diferenciar mayúsculas/minúsculas).
print("\nEjercicio 5:")

palabras = ["casa", "arbol", "sol", "elefante", "luna", "coche"]

letra = input("Escribe una letra: ").lower()
contador = 0

for palabra in palabras:
  if palabra[0].lower() == letra:
    contador +=1

print("Cantidad de palabras que empiezan con esa letra:", contador)

