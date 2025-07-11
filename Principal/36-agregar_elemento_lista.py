#En Python al trabajar con listas, se llega a la necesidad de agregar nuevos elementos a la mismas, para asi, ampliar la cantidad de imformacion 
#con la que estamos trabajando
#*Para esta situacion, contamos con el método append(), el cual nos permite agregar nuevos elementos al final de una lista.
# letras = ["a", "b", "c", "d"]
# letras.append("e")
# letras.append("f")
# letras.append("g")

print("Agregando un elemento a la lista")
letters = ["a", "b", "c", "d"]
print(f"Lista: {letters}")
letters.append("e")
print(f"Lista: {letters}")

print("Agregando tres elementos a la lista")
letters = ["a", "b", "c", "d"]
print(f"Lista: {letters}")
letters.append("e")
letters.append("f")
letters.append("g")
print(f"Lista: {letters}")

print("Agregando tres elementos de distinto tipo de dato a la lista")
letters = ["a", "b", "c", "d"]
print(f"Lista: {letters}")
letters.append("5")
letters.append("2.3")
letters.append("true")
print(f"Lista: {letters}")