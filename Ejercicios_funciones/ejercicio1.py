# 1. Dada una cadena, devolver una lista dividiendo la cadena en subcadenas de dos caracteres.
# Si tiene un nro impar de caracteres, completar el último par con guión bajo.
# "Un ejemplar" -> ["Un", " e", "je", "mp", "la", "r_"]

def de_a_dos(cadena):
    lista = []
    i = 0
    while i < len(cadena):
        pedazo = cadena[i:i+2]
        lista.append(pedazo)
        i = i + 2

    # si el último quedó de 1 solo caracter, le agrego el guión bajo
    if len(lista) > 0:
        if len(lista[-1]) == 1:
            lista[-1] = lista[-1] + "_"
    return lista

print(de_a_dos("Un ejemplarr"))

# Martu: Excelente!!