# 2. Dada una cadena, devolver la cantidad de . que tiene al comienzo de la cadena.
# ".....casa" -> 5

def puntos_al_comienzo(cadena):
    contador = 0
    i = 0
    while i < len(cadena):
        if cadena[i] == ".":
            contador = contador + 1
        else:
            # cuando aparece algo que no es punto, corto
            break
        i = i + 1
    return contador

print(puntos_al_comienzo("..casa."))

# Martu: Muy bien!!