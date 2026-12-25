# 21. Decisiones de un robot
# Enunciado:
# Un robot tiene tres sensores de distancia: uno frontal, uno izquierdo y uno derecho.
# Un obstáculo se considera cercano cuando está a menos de 20 cm.
# Generar aleatoriamente para cada sensor un nro entre 1 y 40 (frontal, izquierdo, derecho).
# Determinar qué acción debe realizar el robot según las siguientes reglas:
# - Si no tiene un obstáculo cercano adelante, avanzar.
# - Si tiene un obstáculo adelante y ambos lados tienen obstáculo, retroceder.
# - Si tiene un obstáculo adelante y ambos lados están libres, girar hacia el lado que tenga
#   mayor distancia. En caso de empate, girar a la derecha.
# - Si tiene un obstáculo adelante y sólo uno de los lados está libre, girar hacia ese lado.
# Ejemplo: frontal = 10 cm, izquierdo = 35 cm, derecho = 60 cm. Resultado: "Girar a la derecha".
# Esta acción se debe repetir 20 veces.

import random

for i in range(20):
    frontal = random.randint(1, 40)
    izquierdo = random.randint(1, 40)
    derecho = random.randint(1, 40)

    print("Frontal:", frontal, "cm Izquierdo:", izquierdo, "cm Derecho:", derecho, "cm")

    if frontal >= 20:
        print("Avanzar")
    elif izquierdo < 20 and derecho < 20:

        print("Retroceder")
    elif izquierdo >= 20 and derecho >= 20:
        if derecho > izquierdo:
            print("Girar a la derecha")
        elif izquierdo > derecho:
            print("Girar a la izquierda")
        else:
            print("Girar a la derecha")  
    elif izquierdo >= 20:
        print("Girar a la izquierda")
    else:
        print("Girar a la derecha")
    print()

# Martu: Perfecto!! :)