#Los metodos istitle() y title() los cuales se utilizan para identificar si la primera letra de cada palabra comienza con mayuscula, y el resto de letras
#se encuentran en minusculas, y de no ser asi, realizar las respectiva conversion.

#? Supongamos que solicitamos al usuario de nuestro programa que introduzca su nombre:

# nombre = "carLOS galLaRDo"
# print(nombre.istitle())
# nombre = nombre.title()
# print(nombre)

#* ----------------------------------------------------------------------

first_name = input("Nombre: ")
last_name = input("Apellido: ")
full_name = f"{first_name} {last_name}"

print()
print(f"¿El formato del metodo title() se ha aplicado?: {full_name.istitle()}")
print(f"Aplicando el metodo title(): {full_name.title()}")
print(f"Volvemos a imprimir el nombre: {full_name}")

print()
full_name = full_name.title()
print(f"¿El formato del metodo title() se ha aplicado?: {full_name.istitle()}")
print(f"Se ha aplicado el metodo title() de manera permanente: {full_name}")
