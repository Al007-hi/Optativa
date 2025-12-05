'''Ejercicio Propuesto 4'''

nombre=input("Introduce tu nombre completo: ")
edad=input("Introduce tu edad: ")
telefono=input("Introduce tu numero de telefono: ")
nickname=input("Introduce tu nickname: ")

valido=True

partes=nombre.split()
if len(partes) != 3 or not all(p)