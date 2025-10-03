###
# 04 - Funciones
# Bloques de codigo reutilizables y parametrizables para hacer tareas especificas
###

""" Definicion de una funcion

def nombre_de_la_funcion(parametro1, parametro2, ...):
    # docstring
    # cuerpo de la funcion
    return valor_de_retorno # opcional

"""

# Ejemplo de una funcion para imprimir algo en consola
def saludar():
    print("¡Hola!")

# Ejemplo ed una funcion con parametro
def saludar_a(nombre):
    print(f"¡Hola, {nombre}!")

saludar_a("Gino")
saludar_a("Maxi")
saludar_a("Gabriela")


# Funciones con mas parametros
def sumar(a, b):
    suma = a + b
    return suma

result = sumar(2, 3)
print(result)

# Documentar las funciones con docstrings
def restar(a, b): 
    """ Esta funcion resta dos numeros y devuelve el resultado."""
    return a - b

# Parametros por defecto
def multiplicar(a, b = 2):
    return a * b

print(multiplicar(2))  # Usa el valor por defecto de b
print(multiplicar(2, 3))  # Usa el valor proporcionado para b

# Argumentos por posicion
def describir_persona(nombre, edad, sexo):
    print(f"Soy {nombre}, tengo {edad} años y soy {sexo}.")

# parametros son posicionales
describir_persona("Gino", 26, "hombre")
describir_persona("hombre", "madeval", 39)

# Argumentos por clave
# Parametros nombrados
describir_persona (nombre="Gino", edad=26, sexo="hombre")
describir_persona (nombre="Gino", edad=26, sexo="hombre")

# Argumentos de longitud de variable (*args):
def sumar_numeros(*args):
    suma = 0
    for numero in args:
        suma += numero
    return suma

print(sumar_numeros(1, 2, 3, 4, 5))
print(sumar_numeros(1, 2,))
print(sumar_numeros(1, 2, 3, 4, 5, 7, 8, 9, 10))

# Argumentos de clave-valor variable (**kwargs):
def mostrar_informacion_de(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")

mostrar_informacion_de(nombre="Gino", edad=26, ciudad="Rosario")
print("\n")
mostrar_informacion_de(nombre="Gabriela", edad=59, ciudad="Rosario")
print("\n")
mostrar_informacion_de(nombre="Maxi", edad=36, ciudad="Rosario")
print("\n")
mostrar_informacion_de(super_name="Gino", es_modo=True, perros=5)