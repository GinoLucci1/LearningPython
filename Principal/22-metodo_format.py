##El metodo format nos permite mostrar los valores contenidos en una variable y utilizarlos dentro de una cadena de caracteres, sustituyendo el nombre
#de la variable con un juego de {}, ubicandolas en la posicion donde queres que se muestren dichos valores.

nombre = "Carlos"
edad = 22

print("Hola {} tienes {} años.".format(nombre, edad))

#2

print("Hola {nombre} tienes {edad} años.". format(nombre = "Carlos", edad = 22))

#3

print("Hola {1} tienes {0} años.".format(nombre, edad))