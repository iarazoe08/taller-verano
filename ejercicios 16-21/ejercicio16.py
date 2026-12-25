# 16. Análisis de palabras
# Enunciado:
# Dada una lista de palabras, generar un diccionario cuyas claves sean las palabras
# y cuyos valores sean la cantidad de letras.
# Ejemplo: ["robot", "sensor", "pala", "motor"]
# Resultado: {"robot": 5, "sensor": 6, "pala": 4, "motor": 5}

palabras = ["robot", "sensor", "pala", "motor"]

resultado = {}
for palabra in palabras:
    resultado[palabra] = len(palabra)  

print(resultado)

# Martu: Excelente!