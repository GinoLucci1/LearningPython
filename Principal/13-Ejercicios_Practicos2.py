#Desarrollar un programa que solicite un número entero desde teclado al usuario, posteriormente, el programa deberá determinar e indicar a través de un
#mensaje, si el número introducido es par o impar.

#*Requerimientos indispensables:

#!El mensaje en pantalla deberá mostrar la frase el número es par o impar, junto con el número que el usuario introdujo desde teclado, por ejemplo:

#? "El número 8 es par."
#? "El número 5 es impar."

print("*******************************************************\n")
print("* Programa que determina si un numero es par o impar *")
print("*******************************************************\n")

numero_uno = int(input("Por favor introduce un numero entero: "))

if numero_uno % 2 == 0:
    print("El numero", numero_uno, "Es PAR.")
elif numero_uno % 2 == 1:
    print("El numero", numero_uno, "Es IMPAR.")





