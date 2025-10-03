##
# 01 - Expresiones regulares

""" Las expresiones regulares son una secuencia de caracteres que forman un patrón de búsqueda. Se utilizan para la busqueda
de cadenas de texto, validacion de datos, etc. """

"""¿Por que aprender Regex?

- Busqueda avanzada: Encontrar patrones especificios en textos grandes de forma rapida y precisa. (un editor de Maarkdown solo usando Regex)

- Validacion de datos: Asegurarte que los datos que ingresa un usuario como el email, telefono, etc- son correctos.

- Manipulacion de texto: Extraer, reemplazar y modificar partes de la cadena de texto facilmente.
"""

# 1. Importar el modulo de expresiones regulares "re"
import re
# 2. Crear un patron, que es una cadena de texto que describe lo que queremos encontrar.
pattern = "Hola"
# 3. El texto donde queremos buscar
text = "Hola mundo"
# 4. Usar la función de busqueda de "re"
result = re.search(pattern, text)

if result:
    print("Patron encontrado")
else:
    print("Patron no encontrado")

# . group() devuelve la cadena que coincide con el pattern
print (result.group())

# .start() devolver la posicion inicial de la coincidencia
print (result.start())

# .end() devuelve la posicion final de la coincidencia
print (result.end())

#EJERCICIO 01
#Encuentra la primera ocurrencia de la palabra "IA" en el siguiente texto:
#e indica en que posicion empieza y termina la concidencia.
text = "Todo el mundo dice que la IA nos va a quitar el trabajo. Pero solo hace falta ver cómo la puede cagar con las Regex para ir con cuidado"
pattern = "IA"
found_ia = re.search(pattern, text)

if found_ia:
    print(f"He encontrado el patrón en el texto en la posición {found_ia.start()} y termina el posicion{found_ia.end()}")
else:
    print("No he encontrado el patron en el texto")






































































    