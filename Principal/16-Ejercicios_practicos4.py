#Desarrollar una calculadora con las siguientes caracteristicas:

#* 1. La calculadora debera ser capaz de calcular las operaciones de suma, resta, multiplicacion, division, division entera, exponente y módulo o resto.
#* 2. La calculadora deberá tener un menú de opciones donde el usuario pueda elegir cual es la operación que desea ejecutar.
#* 3. La calculadora deberá solicitar unicamente dos valores por cada operación.

#!Requerimientos indispensables:

#?El codigo de este programa debera funcionar con una unica variable que se llamará 'numero', es decir, no se permite la implementacion de otra variable.

print("Calculadora con una sola variable")

print("********************")
print("* Menú de opciones *")
print("********************")

print ("1. Suma")
print ("2. Resta")
print ("3. Multiplicación")
print ("4. División")
print ("5. Division entera")
print ("6. Exponente")
print ("7. Modulo o resto\n")
 
numero = int(input("Introduce la opcion deseada:"))

if numero == 1:

    print("Elegiste suma\n")
    numero = int(input("Introduce el primer numero:"))
    numero += int(input("Introduce el segundo numero:"))
    print("El resultado de la suma es:", numero)

elif numero == 2:

    print("Elegiste resta\n")
    numero = int(input("Introduce el primer numero:"))
    numero -= int(input("Introduce el segundo numero:"))
    print("El resultado de la resta es:", numero)

elif numero == 3:

    print("Elegiste multiplicación\n")
    numero = int(input("Introduce el primer numero:"))
    numero *= int(input("Introduce el segundo numero:"))
    print("El resultado de la multiplicación es:", numero)

elif numero == 4:

    print("Elegiste division\n")
    numero = float(input("Introduce el primer numero:"))
    numero /= float(input("Introduce el segundo numero:"))
    print("El resultado de la division es:", round (numero, 2))

elif numero == 5:

    print("Elegiste division entera\n")
    numero = int(input("Introduce el primer numero:"))
    numero //= int(input("Introduce el segundo numero:"))
    print("El resultado de la division entera es:", numero)

elif numero == 6:

    print("Elegiste exponente\n")
    numero = int(input("Introduce el primer numero:"))
    numero **= int(input("Introduce el segundo numero:"))
    print("El resultado del exponente es:", numero)

elif numero == 7:

    print("Elegiste modulo o resto\n")
    numero = int(input("Introduce el primer numero:"))
    numero %= int(input("Introduce el segundo numero:"))
    print("El modulo o resto es:", numero)

else:
    print("La opcion elegida no es valida, vuelve a intentar")