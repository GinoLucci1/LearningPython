#Estas sentencias se presentan cuando por el camino de veradero falso de una sentencia condicional hay otra sentencia condicional
#Es decir, cuando trabajamos con sentencias cnnondicionales simples, compuestos o multiples, podemos colocar dentro de una instruccion o instrucciones a 
#ejecutar de cada una de estas sentencias, otra sentencia condicional.

#*Las sentencias condicionales anidadas consisten en tener una instruccion condicional dentro de otra, y dependiendo de si la condicion de la primera
#*sentencia condicional se cumple o no se cumple, se ejecutará otra sentencia condicional.

print("==========")
print ("Conversor")
print("========== \n")

print("Menú de opciones: \n")
print("Presiona 1 para convertir de número a palabra.")
print("Presiona 2 para convertir de palabra a número.")

opcion = int(input("¿Cual es tu opcion deseada?:"))

if opcion == 1:
    print("\n Conversor de número a palabra. \n")

    opcion_uno = int(input("¿Cual es el numero que deseas conventir a palabra?: "))

    if opcion_uno == 1:
        print("El numero es 'UNO'")
    elif opcion_uno == 2:
        print("El numero es 'DOS'")
    elif opcion_uno == 3:
        print("El numero es 'TRES'")
    elif opcion_uno == 4:
        print("El numero es 'CUATRO'")
    elif opcion_uno == 5:
        print("El numero es 'CINCO'")
    else:
        print("El numero seleccionado no esta registrado.")

elif opcion == 2:
    print("\n Conversor de palabra a número. \n")

    opcion_dos = input("¿Cual es la palabra que deseas conventir a número?: ")
    opcion_dos = opcion_dos.lower() #El usuario al escribir algo en mayuscula, con esta linea la convierte en minuscula.

    if opcion_dos == "uno":
        print("El numero es '1'")
    elif opcion_dos == "dos":
        print("El numero es '2'")
    elif opcion_dos == "tres":
        print("El numero es '3'")
    elif opcion_dos == "cuatro":
        print("El numero es '4'")
    elif opcion_dos == "cinco":
        print("El numero es '5'")
    else:
        print("El numero seleccionado no esta registrado.")

else:
    print("Opcion no disponible.")

print("Fin.")




