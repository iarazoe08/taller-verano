# 3. Dado un conjunto de números, y un número aparte, devolver cuál es el número
# del conjunto más cercano al dado.
# {4,6,12,15,22}, 9 -> 6 (podría haber devuelto 12 también)

def mas_cercano(conjunto, numero):
    primero = True
    for n in conjunto:
        diferencia = n - numero
        if diferencia < 0:
            diferencia = diferencia * -1  # valor absoluto a mano

        if primero == True:
            cercano = n
            menor_dif = diferencia
            primero = False
        else:
            if diferencia < menor_dif:
                menor_dif = diferencia
                cercano = n
    return cercano


print(mas_cercano({4, 6, 12, 15, 22}, 1111))

# Martu: Muy bien!! Yo creo que podrías usar abs() para simplificar el cálculo de la diferencia y también definir las variables
# cercano y menor_dif antes del bucle para simplificar el código... :)


def mas_cercano(conjunto, numero):
    lista = list(conjunto)
    cercano = lista[0]
    menor_dif = abs(lista[0] - numero)

    for n in lista:
        diferencia = abs(n - numero)
        if diferencia < menor_dif:
            menor_dif = diferencia
            cercano = n
    return cercano


print(mas_cercano({4, 6, 12, 15, 22}, 1111))

# Martu: Mucho mejor!!!