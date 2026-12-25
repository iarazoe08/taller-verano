# 10) Dado un número entero, imprimir la cantidad de ceros que hay al final del número.

numero = 180100
cantidad_ceros = len(str(numero)) - len(str(int(str(numero)[::-1])))
print(cantidad_ceros)  

# Martu: Impecable!!! Me gustó cómo resolviste el problema :)