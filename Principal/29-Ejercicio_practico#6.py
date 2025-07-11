#Desarrollar un programa que invierta una cadena de caracteres, y a su vez, esta cadena de caracteres debera ser ingresada por el usuario desde teclado.

#! string = "Hola"
#! string_reversed = ""

#! for character in string:
#!     string_reversed = character + string_reversed

#!print(string_reversed)

string = input("Introduce una string para invertirlo: ")
string_reversed = ""

for character in string:
    string_reversed = character + string_reversed

print (string_reversed)

