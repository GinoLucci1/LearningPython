#Son simbolos que se usan para comparar dos valores, y generalmente son utilizados en las sentencias condicionales para la toma de decisiones

#*Al utilizar operadores relacionales dentro de una sentecia condicional, si el resultado de la comparacion es correcta, la expresion o condicion
#* es considerada verdadera(true), y en caso contrario será falsa(false).

#! < menor que.. 5 < 4
#! > mayor que.. 7 > 5
#! <= menor que o igual a.. 5 <= 4
#! >= mayor que igual a.. 7 >= 4
#! == igual a.. 5 == 5
#! != No igual a (diferente).. 4 != 5

print("Introduce dos numeros a comparar: \n")

num_uno = int(input("Introduce el primer numero: "))
num_dos = int(input("Instruduce el segundo numero: "))

print("\n Los números a comparar son: ", num_uno, " y ", num_dos, "\n")

if num_uno == num_dos:
    print("Es igual...")
if num_uno != num_dos:
    print("Es diferente...")
if num_uno < num_dos:
    print("Es menor...")
if num_uno > num_dos:
    print ("Es mayor...")
if num_uno <= num_dos:
    print ("Es menor o igual...")
if num_uno >= num_dos:
    print ("Es mayor o igual...")