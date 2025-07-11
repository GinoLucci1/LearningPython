#Desarrollar un programa que solicite una frase desde teclado, asi como un caracter en especifico, ya sea una letra, un numero o caracter especial.

#Posteriormente, el programa deberá imprimir en pantalla la frase ingresada desde teclado, "sin vocales", y en caso de que el caracter en especifico sea
#parte de la frase, el bucle debera finalizar una ejecución.

#! Requerimientos indispensables

#*Utilizar un ciclo o bucle, ya sea while o for.

#*Considerar que el usuario puede ingresar vocales en mayusculas y/o minusculas.

string = input("Introduce una frase: ")
letter = input("¿Con que frase deseas terminar el bucle?: ")

for character in string:
    if character.lower() == letter.lower():
        break
    elif character.lower() == "a":
        continue
    elif character.lower() == "e":
        continue
    elif character.lower() == "i":
        continue
    elif character.lower() == "o":
        continue
    elif character.lower() == "u":
        continue
    print(character,end="") 

    
