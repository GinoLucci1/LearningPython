###
# 04 - Dictionaries
#Los diccionarios son colecciones de pares clave-valor.
# Sirven para almacenar datos relacionados.
###

# ejemplo tipico de diccionario
persona = {
    "nombre": "Juan",
    "edad": 30,
    "es_estudiante": True,
    "Calificaciones": [7, 8, 9],
    "socials": {
        "twitter": "@juan",
        "instagram": "@juan_insta",
        "facebook": "@juan_fb"
    }
}

# para acceder a los valores
print(persona["nombre"])  # Juan
print(persona["Calificaciones"][2])
print(persona["socials"]["twitter"])  # @juan

# cambiar valores al acceder
persona["nombre"] = "Pedro"
persona["Calificaciones"][2] = 10

# eliminar completamente una propiedad
del persona["edad"]
print(persona)

es_estudiante = persona.pop("es_estudiante")  # elimina y devuelve el valor
print(es_estudiante)  # True

# sobreescribir un diccionario con otro diccionario
a = {"name": "Gino", "age": 27}
b = {"name": "Gabi", "es_estudiante": True}

a.update(b)  # a ahora tiene los valores de b
print(a)  # {'name': 'Gabi', 'age': 27, 'es_estudiante': True} 

# comprobar si existe una propiedad
print("name" in persona) # false
print("nombre" in persona) # true

# obtener todas las claves
print("\nKeys:")
print(persona.keys())

# obtener todos los valores
print("\nvalues:")
print(persona.values())

# obtener tanto clave como valor
print("\nitems:")
print(persona.items())

for key, value in persona.items():
    print(f"{key}: {value}")                                                                                                                                                                                                                                                                                                                                                    