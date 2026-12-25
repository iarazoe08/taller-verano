# 14) Dadas dos listas con nombres de participantes (pueden repetirse), determinar:
# - Cuántas personas distintas participaron en total.
# - Cuántas participaron en ambas competencias.
# - Cuántas participaron en una sola competencia.

soccer = ["Ana", "Juan", "Pedro", "Ana"]
rescue = ["Pedro", "Lucía", "Ana", "Sofía"]

# Convierto a conjuntos para sacar repetidos
s1 = set(soccer)
s2 = set(rescue)

total = len(s1 | s2)      # todas las personas distintas (unión)
ambas = len(s1 & s2)      # las que están en las dos (intersección)
una_sola = total - ambas  # las que participaron en una sola

print("En total:", total)
print("En ambas:", ambas)
print("En una sola:", una_sola)

# Martu: Muy bien!!