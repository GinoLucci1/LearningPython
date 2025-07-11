#Para acceder a los elementos de una lista, es necesario apoyarnos de los indices, los cuales, le indicaran a nuestro programa la posicion exacta del
#elemento con el cual deseamos trabajar dentro de la lista.

marcas = ["Apple", "Samsung", "Xiaomi", "Huawei"]


marcas[1:3]


# marcas[4]
#! list index out of range
#? Indica que el numero indicado de posicion esta pasado de la cantidad de elementos que hay.

print("Accediendo a las posiciones de una lista")
marcas = ["Apple", "Samsung", "Xiaomi", "Huawei"]

print (f"\nLista completa: {marcas}")

print(f"\n¿Cuantos elementos tiene la lista? - len(marcas): {len(marcas)}")

print(f"\nmarcas[1]: {marcas[1]}")

print(f"\nmarcas[-3]: {marcas[-3]}")

print(f"\nmarcas[1:3]: {marcas[1:3]}")

print(f"\nmarcas[:2]: {marcas[:2]}")

print(f"\nmarcas[1:]: {marcas[1:]}")

print(f"\nmarcas[:]: {marcas[:]}")
print(marcas)
