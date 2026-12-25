# 17. Diferencias entre mediciones
# Enunciado:
# Dada una lista de mediciones de distancia realizadas por un robot, generar una nueva lista
# que contenga las diferencias entre cada medición y la anterior.
# Ejemplo: [100, 85, 70, 75, 50] -> [-15, -15, 5, -25]

mediciones = [100, 85, 70, 75, 50]

diferencias = []
for i in range(1, len(mediciones)):  # empiezo en 1 para poder comparar con la anterior
    diferencia = mediciones[i] - mediciones[i - 1]
    diferencias.append(diferencia)

print(diferencias)

# Martu: Genial!!