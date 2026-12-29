# 6. Dada una cadena, devolver la cantidad de dígitos que hay en la cadena.
# "Acá tenemos 2 dígitos" -> 1

def contar_digitos(cadena):
    contador = 0
    for caracter in cadena:
        if caracter in "0123456789":
            contador = contador + 1
    return contador

print(contar_digitos("Acá tenemos 2 dígitos"))

# Martu: Perfecto!