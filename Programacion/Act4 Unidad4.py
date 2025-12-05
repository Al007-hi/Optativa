'''Ejercicio Propuesto 4'''

while True:

    nombre=input("Introduce tu nombre completo: ")
    edad=input("Introduce tu edad: ")
    telefono=input("Introduce tu numero de telefono: ")
    nickname=input("Introduce tu nickname: ")

    valido=True

    #nombre y apellidos
    partes = nombre.split() #divide el nombre en palabras
    if len(partes) != 3: #len(partes) !=3 comprueba que haya 3 palabras
        print(" Nombre y Apellidos incorrectos")
    valido = False

    # Validar edad
    if not edad.isdigit(): #Que compruebe que son digitos
        print(" Edad incorrecta")
    valido = False

    if not (telefono.isdigit() and len(telefono) == 9): #Que compruebe que son digitos y la longitud iguala a 9 caracteres.
        print(" Teléfono incorrecto")
    valido = False

    # Validar nickname
    if not nickname.isalnum(): #Comprueba que el apodo sea lafanumerico
        print(" Nickname incorrecto")
    valido = False
    
    if valido:
        print(" Todos los datos son válidos")

    salir = input("¿Quieres terminar la validación? (s/n): ")
    if salir.lower() == "s":
        break