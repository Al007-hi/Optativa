'''Ejercicio Propuesto 3'''

palabra1=input("Una= ")
palabra2=input("Dos= ")

if palabra1 == palabra2:
    print("Son exactamente iguales")
elif palabra1.lower() == palabra2.lower():
    print("Iguales")
else:
    print("Diferentes")
