#Una de las grandes ventajas de trabajar con listas, es que podemos modificar cada uno de sus elementos, de acuerdo a nuestras necesidades.
#Modificar los elementos es sencillo ya que la sintaxis que usa es similar a la que utilizamos para acceder a elementos de una lista.

# vocales = ["a", "e", "i", "o", "u"]

# vocales [0] = "x"

# vocales[1:3] = ["x", "y", "z"]

# print (vocales)

print ("Modificando vocales[1] = 'x'")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[1] = 'x'
print(f"Lista vocales: {vocales}")


print ("Modificando vocales[1] = 2")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[1] = 2
print(f"Lista vocales: {vocales}")


print ("Modificando vocales[-1] = 'x")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[-1] = 'x'
print(f"Lista vocales: {vocales}")


print ("Modificando vocales[2:4] = ['x', 'y']")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[2:4] = ['x', 'y']
print(f"Lista vocales: {vocales}")


print ("Modificando vocales[1:3] = 'x', 'y'")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[1:3] = 'x'
print(f"Lista vocales: {vocales}")


print ("Modificando vocales[1:3] = 'x', 'y', 'z'")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[1:3] = ['x', 'y']
print(f"Lista vocales: {vocales}")


print ("Modificando vocales[:2] = 'x', 'y', 'z'")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[1:3] = ['x', 'y', 'z']
print(f"Lista vocales: {vocales}")

print ("Modificando vocales[:2] = 'x', 'y', 'z'")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[:2] = ['x', 'y', 'z']
print(f"Lista vocales: {vocales}")


print ("Modificando vocales[0:3] = 'x', 'y'")
vocales = ["a", "e", "i" "o" "u"]
print(f"\nLista vocales: {vocales}")
vocales[0:3] = ['x', 'y']
print(f"Lista vocales: {vocales}")