# 7. Dado un número M y una lista con varios diccionarios de la forma
# {"prod": "manzana", "pre": 5.5}, devolver una lista con los M productos más caros.
# 2, [{"prod":"pan", "pre": 100}, {"prod":"arroz", "pre": 50}, {"prod":"leche", "pre": 90}, {"prod":"carne", "pre": 300}]
# -> [{"prod":"pan", "pre": 100}, {"prod":"carne", "pre": 300}]

def productos_mas_caros(m, lista_prod):
    copia = lista_prod.copy()
    resultado = []
    cont = 0

    while cont < m and len(copia) > 0:
        # busco la posición del producto más caro en la copia
        pos_mayor = 0
        i = 1
        while i < len(copia):
            if copia[i]["pre"] > copia[pos_mayor]["pre"]:
                pos_mayor = i
            i = i + 1
        resultado.append(copia[pos_mayor])
        copia.pop(pos_mayor)  # lo saco para buscar el siguiente más caro
        cont = cont + 1

    return resultado

productos = [
    {"prod": "pan", "pre": 100},
    {"prod": "arroz", "pre": 50},
    {"prod": "leche", "pre": 90},
    {"prod": "carne", "pre": 300}
]
print(productos_mas_caros(1, productos))

# Martu: Perfecto!!!