# 7. Círculos en el mapa
#
# En el mapa de un robot de rescate, cada zona peligrosa se representa con un círculo. Crear la clase Circulo, con los atributos x, y (la posición del centro) y radio.
#
# a) Crear el constructor, que recibe x, y, radio.
# b) Crear los métodos area() y perimetro().
# c) Crear el método escalar(factor), que multiplica el radio por ese factor.
# d) Crear el método distancia(x, y), que devuelve la distancia entre el centro del círculo y ese punto. Se calcula como la raíz cuadrada de (diferencia en x)² + (diferencia en y)². Se puede usar math.sqrt.
# e) Crear el método contienePunto(x, y), que devuelve True si el punto está dentro del círculo o justo en el borde.
# f) Crear el método relacion(otroCirculo), que compara la distancia entre los dos centros con los radios, y devuelve:
# "separados", si la distancia es mayor que la suma de los radios.
# "uno dentro del otro", si la distancia es menor o igual que la diferencia entre el radio más grande y el más chico.
# "se tocan", en cualquier otro caso.
# g) Fuera de la clase, crear la función esSeguro(x, y, zonas), que recibe un punto y una lista de círculos, y devuelve True si el punto no está dentro de ninguno.
# h) Fuera de la clase, crear la función caminoSeguro(puntos, zonas), que recibe una lista de tuplas (x, y) y una lista de círculos, y devuelve el primer punto peligroso del camino. Si todos son seguros, devuelve None.

import math

class Circulo:
    def __init__(self, x, y, radio):
        self.x = x
        self.y = y
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio

    def escalar(self, factor):
        self.radio = self.radio * factor

    def distancia(self, x, y):
        dx = x - self.x
        dy = y - self.y
        return math.sqrt(dx ** 2 + dy ** 2)

    def contienePunto(self, x, y):
        if self.distancia(x, y) <= self.radio:
            return True
        else:
            return False

    def relacion(self, otroCirculo):
        dist = self.distancia(otroCirculo.x, otroCirculo.y)
        suma = self.radio + otroCirculo.radio
        if dist > suma:
            return "separados"
        if self.radio >= otroCirculo.radio:
            diferencia = self.radio - otroCirculo.radio
        else:
            diferencia = otroCirculo.radio - self.radio
        if dist <= diferencia:
            return "uno dentro del otro"
        return "se tocan"


def esSeguro(x, y, zonas):
    for zona in zonas:
        if zona.contienePunto(x, y):
            return False
    return True


def caminoSeguro(puntos, zonas):
    for punto in puntos:
        if esSeguro(punto[0], punto[1], zonas) == False:
            return punto
    return None


# Pruebas
z1 = Circulo(0, 0, 3)
z2 = Circulo(10, 0, 2)

print("Área z1:", z1.area())
print("Perímetro z1:", z1.perimetro())
print("Distancia de z1 a (3, 4):", z1.distancia(3, 4))
print("¿Contiene (3, 0)?:", z1.contienePunto(3, 0))
print("¿Contiene (4, 0)?:", z1.contienePunto(4, 0))
print("z1 y z2:", z1.relacion(z2))
print("z1 y uno adentro:", z1.relacion(Circulo(1, 0, 1)))
print("z1 y uno tocándolo:", z1.relacion(Circulo(5, 0, 2)))
print("¿(0, 0) es seguro?:", esSeguro(0, 0, [z1, z2]))
print("¿(6, 0) es seguro?:", esSeguro(6, 0, [z1, z2]))
print("Primer punto peligroso:", caminoSeguro([(6, 0), (0, 0), (20, 0)], [z1, z2]))
print("Camino seguro:", caminoSeguro([(6, 0), (20, 0)], [z1, z2]))
z1.escalar(2)
print("Radio de z1 después de escalar(2):", z1.radio)