# 5. Dado una cadena, devolver la cadena con cada palabra invertida.
# La cadena tiene sólo caracteres alfanuméricos y espacios.
# "Esto es ejemplo" -> "otsE se olpmeje"

def invertir_palabras(cadena):
    palabras = cadena.split(" ")
    nueva_lista = []

    for palabra in palabras:
        palabra_invertida = palabra[::-1]
        nueva_lista.append(palabra_invertida)

    resultado = " ".join(nueva_lista)
    return resultado

print(invertir_palabras("Esto es ejemplo"))

# Martu: Impecable