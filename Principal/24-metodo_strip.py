#En Python, al trabajar con cadenas de caracteres, en ocasiones surge la necesidad de eliminar espacios en blanco o algún caracter en especifico, ya sea
#al inicio, o bien, a final de la cadena.

#Para apoyarnos ante esta situación, en Python contamos con tres metodos de gran utilidad.

#? strip(), lstrip() y rstrip().

#*El metodo strip(), se utiliza para eliminar caracteres espeficidados al inicio y al final de una cadena de caracteres, tomando en cuenta que si a el
#*metodo strip() no se le especifica uno o mas caracteres a eliminar, solo eliminara espacios en blanco y salto de linea.
#*El metodo strip() solo puede eliminar los caracteres al inicio y al final de la cadena, y no los caracteres que se encuentren en la parte central.

cadena = " Hola Gino "
cadena = cadena.strip()
print(cadena)

#* -----------------------------------------------------------------------------------------------------------------------------

cadena = "\tHola Gino\n"
print (cadena)

cadena = cadena.strip()
print(cadena)