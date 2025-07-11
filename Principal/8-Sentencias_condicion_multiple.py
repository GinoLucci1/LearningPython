#Estas sentencias tienen como finalidad, la toma de decisiones especializadas que permiten evaluar una variable con distintos resultados,
#ejecutando para cada caso una serie de instrucciones específicas.
#*La sentencia condicional multiple, nos permite elegir una ruta de entre varias rutas posibles, con base al valor de una variable que actúa como selector.
print("==============================")
print("Conventidor de numeros a letras")
print("==============================")

num_uno= int (input("¿Cual es el numero que deseas convertir?: "))

if num_uno == 1:
    print("El numero es 'Uno'")
elif num_uno ==2:
    print("El numero es 'Dos'")
elif num_uno == 3:
    print("El numero es 'Tres'")
elif num_uno == 4:
    print("El numero es 'Cuatro'")
elif num_uno == 5:
    print("El numero es 'Cinco'")
else:
    print("Este programa solo puede conventir hasta el numero 5")

print("Fin.")
