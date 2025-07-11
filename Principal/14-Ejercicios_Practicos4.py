#------------------------------------------------------------------------------------------------------------------------------------------------------
#*Desarrollar un programa que solicite tres numeros enteros desde teclado al usuario, posteriormente, el programa debera determinar e indicar a traves
#*de un mensaje en pantalla, cual de los tres numeros es el mas grande.

#! Requerimientos indispensables:

#*El mensaje en pantalla deberá mostrar el número que resulto ser el mas grande de los tres, por ejemplo:

#?"El numero 10 es el numero mas grande de los tres."

print("* Programa para determinar ¿Cual es el numero mas grande de tres numeros? *")

numero_uno = int(input("Introduce el primer numero: "))
numero_dos = int(input("Introduce el segundo numero: "))
numero_tres = int(input("Introduce el tercer numero: "))

if numero_uno > numero_dos and numero_uno > numero_tres:
    print("El numero", numero_uno, "es el mas grande de los tres") 
else:
    if numero_dos > numero_tres:
        print("El numero", numero_dos, "es el mas grande de los tres")
    else:  
            print("El numero", numero_tres, "es el mas grande de los tres")

print("Fin.")

# promedio = (numero_uno + numero_dos + numero_tres) < 3
# promedio = int (promedio)