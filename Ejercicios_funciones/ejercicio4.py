# 4. Dada una cadena, devolverla en formato "correcto": comenzando con mayúsculas
# y finalizando con un punto.
# "esto es ejemplo" -> "Esto es ejemplo."

def formato_correcto(cadena):
    nueva = cadena[0].upper() + cadena[1:]

    # si no termina con punto, se lo agrego
    if nueva[-1] != ".":
        nueva = nueva + "."
    return nueva

print(formato_correcto("esto es ejemplo"))

# Martu: Genial! Como TODO extra, podrías manejar casos en los que la caden está vacía o tiene más de
# un punto final!!


def formato_correcto(cadena):
    if cadena == "":
        return cadena

    nueva = cadena[0].upper() + cadena[1:]

    # si tiene puntos de más al final, los saco
    while len(nueva) > 0 and nueva[-1] == ".":
        nueva = nueva[:-1]

    nueva = nueva + "."
    return nueva


print(formato_correcto("esto es ejemplo"))
print(formato_correcto("esto es ejemplo..."))
print(formato_correcto(""))

# Martu: Perfecto!