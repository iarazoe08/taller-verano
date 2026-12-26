# 18. Descarga de una batería
# Enunciado:
# El programa genera un número secreto entre 1 y 100.
# El usuario debe intentar adivinarlo ingresando números.
# Después de cada intento, el programa debe indicar si el número secreto es mayor o menor
# que el ingresado.
# Cuando el usuario acierta, debe felicitarlo e imprimir la cantidad de intentos realizados.

import random  

nume = random.randint(1, 100)  
intentos = 0
adivino = False

while adivino == False:
    intento = int(input("Adiviná el número (1 a 100): "))
    intentos += 1

    if intento == nume:
        print("¡Felicitaciones! Adivinaste.")
        print("Cantidad de intentos:", intentos)
        adivino = True
    elif intento < nume:
        print("El número secreto es mayor.")
    else:
        print("El número secreto es menor.")

# Martu: Perfecto!