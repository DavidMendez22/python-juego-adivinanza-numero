# adivinar el numero

import random


def juego_adivinanza():
    # generar un numero del 1 al 100
    numero_secreto = random.randint(1, 100)
    intentos = 0
    adivinado = False

    print("Bienvenido al juego de adivinanza de numero")
    print("Debes adivinar un numero entre el 1 al 100")
    print("Intenta adivinarlo!")

    while not adivinado:
        # solicitar un numero
        adivinanza = input("Ingresa un numero del 1 al 100: ")

        if adivinanza.isdigit():
            adivinanza = int(adivinanza)
            intentos += 1

            if adivinanza < numero_secreto:
                print(f"El numero secreto es mayor a {adivinanza}")
            elif adivinanza > numero_secreto:
                print(f"El numero secreto es menor a {adivinanza}")
            else:
                print(
                    f"Felicitaciones has ganado!, El numero {adivinanza} es el numero secreto y lo haz logrado en {intentos} intentos"
                )
                adivinado = True
        else:
            print("Por favor introduzca un numero valido entre el 1 al 100")


juego_adivinanza()
