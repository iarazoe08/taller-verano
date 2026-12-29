# 8. Dadas una cadena C1, y una cadena C2, devolver la posición de la SEGUNDA vez
# que aparece C2 dentro de C1. Si no aparece o lo hace una sola vez, devolver None.
# "Esto es una estatua", "st" -> 13
# "Esto es una estatua", "una" -> None

def segunda_aparicion(c1, c2):
    contador = 0
    i = 0
    while i <= len(c1) - len(c2):
        parte = c1[i:i+len(c2)]
        if parte == c2:
            contador = contador + 1
            if contador == 2:
                return i
        i = i + 1
    return None

print(segunda_aparicion("Esto es una estatua", "es"))
print(segunda_aparicion("Esto es una estatua", "una"))

# Martu: Impecable! :)