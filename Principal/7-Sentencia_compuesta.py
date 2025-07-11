#Las sentencias condicionales compuestas, son aquellas que nos permiten tener una instruccion a ejecutar de acuerdo a la condicion establecida.
#*Jamas se ejecutaran de manera simultanea las instrucciones de ambas ramas, unicamente, se ejecutaran la instruccion correspondiente a la rama de
#*verdadero o falso, cuya decision es determinada por la condicion establecida.

print("Sistema para calcular el promedio de un alumno.")

nombre = input("Para comenzar, ¿Cual es tu nombre?: ")

matematicas = float(input(nombre + " ¿Cual es tu calificacion en matematicas?: "))
quimica = float(input(nombre + " ¿Cual es tu calificacion en quimica?: "))
biologia = float(input(nombre + " ¿Cual es tu calificacion en biologia?: "))

promedio = (matematicas + quimica + biologia) / 3

if promedio >= 6:
    print('Felicidades ' + nombre + ' "aprobaste" con un promedio de: ', promedio)
    print('Felicidades ' + nombre + ' "aprobaste" con un promedio de: ', round(promedio, 2))
else:
    print("Lo sentimos " + nombre + " has 'reprobado' con un promedio de: ", promedio)
    print("Lo sentimos " + nombre + " has 'reprobado' con un promedio de: ",round(promedio, 2))

print("Fin.")
