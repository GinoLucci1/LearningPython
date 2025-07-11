#Desarrollar un programa que muestre en pantalla, la tabla de multiplicar de un numero cualquiera, este numero debera ser solicitado e ingresado desde teclado.

# string = input("¿Que tabla de multiplicar quieres ver?: ")
num = int(input("¿Que tabla de multiplicar quieres ver?:"))

print(f"La tabla del {num} es:")
for i in range(11):
    print(f"{num} x {i} = {num * i}")
