## El parametro end, se utiliza para agregar cualquier cadena de caracteres al final de la salida e impresion en pantalla de la funcion print().
##Ademas por defecto la funcion print() genera un salto de linea al terminar su ejecucion, sin embargo, con ayuda del parametro end, es posible evitar el salto de linea.

print("Esto es un", end="")
print(" ejemplo")

##!El parametro sep, se utiliza para dar formato a las cadenas de caracteres que deber imprimirse en pantalla, agregando un separado entre cadenas
##!que se imprimirán

print("1","2","3","4","5", sep="-")