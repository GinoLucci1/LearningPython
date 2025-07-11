#Desarrollar un programa que imprima en pantalla la Sucesion de Fibonacci desde el numero 0 hasta el número 1597, de manera horizontal.

#!Ejemplo:
#* 0 1 1 2 3 5 8 13 24 34 55 89 144 233 377 610 987 1597

#?Requerimientos indispensables:

#?El programa deberá tener un máximo de 7 lineas de codigo.

num_uno, num_dos = 0, 1

while num_dos <= 1597:
    print(num_uno, num_dos, end=" ")
    num_uno = num_uno + num_dos
    num_dos = num_uno + num_dos


