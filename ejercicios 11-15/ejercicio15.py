# 15) Robot en un terreno (diccionario con claves (x, y)).
# Dada la posición actual y un desplazamiento (dx, dy):
# - Calcular coordenadas de destino.
# - Indicar si el destino pertenece a la zona explorada.
# - Indicar si es posible desplazarse hasta allí (registrada y sin obstáculo).
# Debe funcionar también cuando el destino no existe, sin generar error.


mapa = {
    (0, 0): "libre",
    (1, 0): "obstaculo",
    (2, 0): "libre",
    (0, 1): "victima",
    (1, 1): "libre"
}

pos_actual = (0, 0)
mov_x, mov_y = 0, 0  # desplazamiento

pos_destino = (pos_actual[0] + mov_x, pos_actual[1] + mov_y)
print("Destino:", pos_destino)

esta_explorada = pos_destino in mapa
print("Pertenece a la zona explorada:", esta_explorada)

# Se usa "and": si no está explorada, no revisa el contenido y no da error
se_puede_mover = esta_explorada and mapa[pos_destino] != "obstaculo"
print("Es posible desplazarse:", se_puede_mover)

# Martu: Excelente!!!