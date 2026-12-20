# 13) Dada una cadena, imprimir True si cumple simultáneamente:
# - Tiene exactamente nueve caracteres.
# - Sus primeros tres caracteres son iguales a los últimos tres, pero en orden inverso.
# - Los tres caracteres centrales son diferentes entre sí.

cadena = "ABC123CBA"

cond1 = len(cadena) == 9
cond2 = cadena[:3] == cadena[-3:][::-1]  # primeros 3 iguales a últimos 3 en orden inverso
cond3 = cadena[3] != cadena[4] and cadena[3] != cadena[5] and cadena[4] != cadena[5]

print(cond1 and cond2 and cond3)

#Usé and porque la consigna dice que las condiciones se tienen que cumplir al mismo tiempo. El and me da True 
# solo cuando las dos (o las tres) condiciones son verdaderas; si una es falsa, ya da False. Por eso junté 
# todo así: cond1 and cond2 and cond3.

# Martu: Muy bien!!! Poner todas las condiciones en una sola línea con and es correcto.