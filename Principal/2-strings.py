mensaje = "Hola"

mensaje += " "
# Ahora sumo en el espacio vacio (recordar el simbolo "mas igual"(+=))
mensaje += "Ernesto"

print(mensaje)

#CONCATENACIÓN

print ("Concatenación:")

mensaje = "Hola"

espacio = " "

nombre = "Ernesto"

print(mensaje + espacio + nombre)

numero_uno = 4
numero_dos = 6
resultado = numero_uno + numero_dos
#Convertir en string la variable
resultado = str(resultado)
print ("El resultado de la suma es: " + resultado)

# METODO FIND (busqueda de posición)

print("Metodo find")

mensaje = "Hola Ernesto"
buscar_subcadena = mensaje.find("Ernesto")
print (buscar_subcadena)

# EXTRACCION (sacar una porcion de cadena segun su posicion dentro de ella)

print("Extraccion")

mensaje = "Hola Ernesto"
extraer_subcadena = mensaje [1:8]
print(extraer_subcadena)

#COMPARACIÓN

print("Comparacion")

mensaje_uno="Hola"
mensaje_dos="Ernesto"
print (mensaje_uno == mensaje_dos)
