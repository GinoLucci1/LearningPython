#Es necesario utilizar mas de dos condiciones logicas dentro de una misma condicion, con lo cual nos vemos en la necesidad de implementar multiples
#operadores relacionales para crear una expresion logica mucho mas compleja

#*Los operadores lógicos, permiten agrupar condiciones lógicas dentro de una misma condicion. Es decir, con los operadores lógicos tenemos la
#*posibilidad de utilizar multiples operadores relacionales dentro de una misma condición lógica.

#! Conjunción: "and"
#! Disyunción: "or"
#! Negación: "not"

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
print ("Conjunción (and)")

num_uno = int(input("Escribe un numero mayor a 2 y menor a 5: "))

if num_uno > 2 and num_uno < 5:
    print("El numero ", num_uno, "cumple con la condicion. \n")
else:
    print("El numero ", num_uno, " NO cumple con la condición. \n")

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
print ("Disyuncion (or)")

palabra = input("Para cumplir con la condicion escribe 'si' o 'yes':")

if palabra == "si" or palabra == "yes":
    print("La condición se ha cumplido, \n")
else:
    print ("La condicion NO se ha cumplido. \n")

# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
print ("Negacion (not)")

num_uno = int(input("Introduce un numero igual a 5: "))

if not num_uno == 5:
    print("\n El número es diferente de cinco y SI cumple con la condición. \n")
else:
    print("\n El numero es igual a cinco y NO cumple con la condicion. \n")

    