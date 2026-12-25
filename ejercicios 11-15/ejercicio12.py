# 12) Dada una cadena, generar una nueva cadena colocando primero los caracteres
# de las posiciones pares y luego los de las posiciones impares.
# A partir de la cadena cifrada, reconstruir la cadena original.
# Debe funcionar tanto para cadenas de longitud par como impar.

cadena = "holaa"

# Cifrar: posiciones pares  y luego impares 
cifrada = cadena[::2] + cadena[1::2]
print(cifrada)  

# Reconstruir la original a partir de la cifrada
mitad = (len(cifrada) + 1) // 2  
pares = cifrada[:mitad]
impares = cifrada[mitad:]

original = ""
for i in range(len(impares)):
    original += pares[i] + impares[i]

if len(pares) > len(impares):
    original += pares[-1]

print(original)  

# Martu: Muy bien!!