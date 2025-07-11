#Un operador de asignacion, como su nombre lo indica, se encarga de asignar un calor a la variable de la izquierda basado en el valor de la derecha.
#*Es decir, x = y asigna el valor de y a x.

#!Asignacion:
#?Se implementa con ayuda del signo igual a (=), es el mas simple de todos, y asigna a la variable de lado izquierdo cualquier variable o valor de lado derecho
#* X = 5

#!Adición:
#?Se implementa con la conbinacion de los signos +=, asigna en forma de suma a la variable de lado izquierdo, el valor del lado derecho.
#* X = 3
#* X += 5
#* X -> 8

#!Resta:
#?Se implementa con la combinación de los signos -=, asigna en forma de resta a la variable de lado izquierdo, el valor de lado derecho.
#* X = 8
#* X -= 5
#* X -> 3

#!Multiplicación:
#?Se implementa con la combinación de los signos *=, asigna en forma de multiplicacion a la variable de lado izquierdo, el valor del lado derecho.
#* X = 3
#* X *= 5

#!Division:
#?Se implementa con la combinacio de los signos /=, asigna en forma de division a la varibale de lado izquierdo, el valor de lado derecho.
#* X = 10
#* X /= 3

#!Division entera (//=)
#?Se implementa con la combinación de los signos //=, calcula y asigna la division entera de la variable de lado izquierdo, el valor de lado derecho.
#* X = 10
#* X //= 3

#!Asignacion de exponente(**=)
#?Se implementa con la combinacion de los signos **=, calcula y asigna el exponente a la variable de lado izquierdo, el valor de lado derecho.
#* X = 2
#* X **= 5
#* X -> 32

#!Modulo o resto(%=)
#?Se implenta con la combinación de los signos %=, se devuelve y asigna el resto o módulo de la division a la variable de lado izquierdo con el valor de lado derecho.
#* X = 10
#* X %= 2
#* X -> 0

nombre = "Hola "
nombre += input("Escribe tu nombre: ")

print(nombre, ", esto es el incremento y decremento de una variable \n")

print ("Incremento o aumento:")
x = 1
print ("El valor inicial de x es:", x)

x += 1
x += 1
x += 1
x += 1
print("El valor final de x es:", x, "\n")

print("decremento o disminucion:")
print("El valor inicial de x ees:", x)

x -= 1
x -= 1
x -= 1
x -= 1
print("El valor final de x es:", x)
