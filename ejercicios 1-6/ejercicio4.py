# 4) Dada una cadena, indicar si están todos sus caracteres en mayúsculas
#    (alfanuméricos, numéricos y espacios).

cadena= "HOLA 3123"

# Opción 1: comparando con upper()
print(cadena == cadena.upper())

# Opción 2: usando isupper()
print(cadena.isupper())

# Opción 1: cadena.upper()
# upper() devuelve una copia de la cadena con todas las letras convertidas a mayúsculas.
# Los números y espacios no se modifican.
# Luego se compara con la cadena original usando ==.
# Si son iguales, significa que la cadena original ya estaba en mayúsculas.
# Si son distintas, significa que había al menos una letra en minúscula.

# Opción 2: cadena.isupper()
# isupper() revisa la cadena y devuelve True o False.
# Devuelve True cuando hay al menos una letra y todas las letras están en mayúsculas.
# Devuelve False cuando hay alguna letra en minúscula.
# Devuelve False cuando no hay ninguna letra (por ejemplo, si solo hay números o espacios).

# Martu: Genial!