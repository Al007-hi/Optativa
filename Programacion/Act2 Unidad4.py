'''Ejercicio Propuesto 2'''

frase=input("Introduce una frase: ")

#cadena.split(separador) → Divide la cadena por el separador, devolviendo
#cada una de las divisiones en una lista (array). Sino se indica el separador, por
#defecto es el carácter blanco.

palabras=frase.split()
print("Las palabras de la frase son:")

for i in range (0,len(palabras)):
    print(palabras[i])

print("Número de palabras en la frase: ")
