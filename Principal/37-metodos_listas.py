
#*Para insertar en una posicion especifica se usa el metodo INSERT()

metodo_lista = ["a","b", "c", "d"]
metodo_lista.insert(0, "r")

#*Para eliminar un elemento en una posicion especifica de la lista se usa el metodo POP()
vocales = ["a","e", "i", "o", "u"]
vocales.pop(2)

#*Para eliminar un elemento de la lista se usa el metodo REMOVE()
vocales = ["a","e", "i", "o", "u"]
vocales.remove("a")

#*Para eliminar de una posicion a otra en una lista se usa el metodo REMOVE()
vocales = ["a","e", "i", "o", "u"]
del vocales[0:2]

#* Para invertir de posicion una lista se usa el metodo REVERSE()
vocales = ["a","e", "i", "o", "u"]
vocales.reverse()

#* Para ordenar elementos de una lista se usa el metodo SORT()
numeros = [5, 3, 1, 2, 4]
numeros.sort()
vocales = ["a","e", "i", "o", "u"]
vocales.sort(reverse = True)

#* Para localizar dentro de una lista, un elemento especifico se usa el metodo INDEX()
vocales = ["a","e", "i", "o", "u"]
vocales.index("a")
vocales.index("u", 2)
#? Si implementamos un numero al final de la busqueda por ejemplo el 2, esta busqueda empezara a recorrer desde la posicion 2 de las lista, hacia adelante
vocales.index("u", 2, 4)
#? Si implementamos dos numeros en la busqueda por index, el primer numero indica el inicio de la busqueda, el segundo numero indica hasta donde llega la busqueda
