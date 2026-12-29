# 19. Dado un número entero positivo, realizar repetidamente:
# - Si es par, dividirlo por 2.
# - Si es impar, multiplicarlo por 3 y sumarle 1.
# - Terminar cuando el número llegue a 1.
# Imprimir los valores obtenidos y la cantidad de operaciones.

n = 6
operaciones = 0
secuencia = str(n)

while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = n * 3 + 1
    secuencia = secuencia + " -> " + str(n)
    operaciones += 1

print(secuencia)
print("Cantidad de operaciones:", operaciones)

#ME DI CUENTA QUEE NO LO SUBI, MIL DISCULPAS

# Martu: No hay problema!! Muy bien resuelto :)