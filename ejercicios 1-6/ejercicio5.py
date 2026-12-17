# 5) ¿Existe un método "opuesto" a join? Buscarlo y dar un ejemplo de uso.
# "1,2,3,4,5" -> [1, 2, 3, 4, 5]

# join() une los elementos de una secuencia en una sola cadena,
# usando un separador entre cada elemento.
# Ejemplo visto: " --- ".join(lista)  -> junta los elementos con " --- "

# El método opuesto es split().
# split() hace lo contrario: toma una cadena y la separa en una lista.
# El separador que se pone entre paréntesis indica por dónde cortar la cadena.
# Si el separador es ",", corta cada vez que encuentra una coma.

texto = "1,2,3,4,5"
print(texto.split(","))  # Resultado: ['1', '2', '3', '4', '5']

# Aclaración: split() devuelve una lista de cadenas (strings), por eso aparecen
# con comillas ('1' y no 1). 

# Martu: Perfecto!