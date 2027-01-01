# 8. Torneo de robots
#
# Crear la clase RobotLucha, con los atributos nombre, tipo ("fuego", "agua" o "planta"), fuerza (valor entre 1 y 10), vivo (arranca en True) y victorias (arranca en 0).
#
# a) Crear estos atributos decidiendo si son de clase o de instancia:
# fuerzaMaxima, con valor 10.
# bonus, con valor 3.
# ventajas, con el diccionario {"fuego": "planta", "planta": "agua", "agua": "fuego"}. Significa que fuego le gana a planta, planta le gana a agua y agua le gana a fuego.
# b) Crear el constructor, que recibe nombre, tipo y fuerza. Si la fuerza es menor a 1, queda en 1. Si supera la máxima, queda en la máxima.
# c) Crear el método agregarFuerza(valor), que aumenta la fuerza sin superar la máxima. Si el robot no está vivo, no hace nada.
# d) Crear el método poder(otroRobot), que devuelve la fuerza con la que pelea contra ese rival: su fuerza, más el bonus si su tipo le gana al tipo del otro.
# e) Crear el método luchar(otroRobot), que devuelve el robot ganador, con estas reglas:
# Si alguno de los dos no está vivo, o si es el mismo robot, no hay pelea: devuelve None y no cambia nada.
# Gana el que tiene más poder. Al ganador se le resta de su fuerza el poder del perdedor (pero nunca baja de 1) y suma una victoria. El perdedor deja de estar vivo.
# Si tienen el mismo poder, los dos dejan de estar vivos y devuelve None.
# f) Fuera de la clase, crear la función torneo(robots), que recibe una lista de robots. El primero pelea con el segundo, el que gana pelea con el tercero, y así sucesivamente. Después de cada pelea, el ganador recupera 4 de fuerza. Si hay empate, el siguiente robot de la lista ocupa el lugar vacío y espera rival. Devuelve el campeón, o None si no quedó ninguno.
#
# Para pensar: si después de crear los robots escribo RobotLucha.fuerzaMaxima=20, ¿qué robots cambian? ¿Y si escribo r1.fuerzaMaxima=20?

class RobotLucha:
    fuerzaMaxima = 10
    bonus = 3
    ventajas = {"fuego": "planta", "planta": "agua", "agua": "fuego"}

    def __init__(self, nombre, tipo, fuerza):
        self.nombre = nombre
        self.tipo = tipo
        if fuerza < 1:
            fuerza = 1
        if fuerza > self.fuerzaMaxima:
            fuerza = self.fuerzaMaxima
        self.fuerza = fuerza
        self.vivo = True
        self.victorias = 0

    def agregarFuerza(self, valor):
        if self.vivo == True:
            nueva = self.fuerza + valor
            if nueva > self.fuerzaMaxima:
                nueva = self.fuerzaMaxima
            self.fuerza = nueva

    def poder(self, otroRobot):
        gana = False
        for tipoAtaque in self.ventajas:
            if tipoAtaque == self.tipo and self.ventajas[tipoAtaque] == otroRobot.tipo:
                gana = True
        if gana == True:
            return self.fuerza + self.bonus
        else:
            return self.fuerza

    def luchar(self, otroRobot):
        if self == otroRobot:
            return None
        if self.vivo == False:
            return None
        if otroRobot.vivo == False:
            return None

        miPoder = self.poder(otroRobot)
        poderDelOtro = otroRobot.poder(self)

        if miPoder > poderDelOtro:
            nuevaFuerza = self.fuerza - poderDelOtro
            if nuevaFuerza < 1:
                nuevaFuerza = 1
            self.fuerza = nuevaFuerza
            self.victorias = self.victorias + 1
            otroRobot.vivo = False
            ganador = self
        elif poderDelOtro > miPoder:
            nuevaFuerza = otroRobot.fuerza - miPoder
            if nuevaFuerza < 1:
                nuevaFuerza = 1
            otroRobot.fuerza = nuevaFuerza
            otroRobot.victorias = otroRobot.victorias + 1
            self.vivo = False
            ganador = otroRobot
        else:
            self.vivo = False
            otroRobot.vivo = False
            ganador = None
        return ganador


def torneo(robots):
    campeon = None
    i = 0
    while i < len(robots):
        if campeon == None:
            campeon = robots[i]
        else:
            ganador = campeon.luchar(robots[i])
            if ganador == None:
                campeon = None
            else:
                ganador.agregarFuerza(4)
                campeon = ganador
        i = i + 1
    return campeon


# Pruebas
pyro = RobotLucha("Pyro", "fuego", 6)
bicho = RobotLucha("Bicho", "planta", 5)
gotita = RobotLucha("Gotita", "agua", 8)

print("Poder de Pyro contra Bicho:", pyro.poder(bicho))
print("Poder de Bicho contra Pyro:", bicho.poder(pyro))
print("Pyro pelea con sí mismo:", pyro.luchar(pyro))
ganador = pyro.luchar(bicho)
print("Ganador:", ganador.nombre, "| fuerza Pyro:", pyro.fuerza, "| victorias:", pyro.victorias, "| vivo Bicho:", bicho.vivo)
pyro.agregarFuerza(4)
print("Fuerza de Pyro tras recuperar:", pyro.fuerza)
print("Pelea con un muerto:", pyro.luchar(bicho))

r1 = RobotLucha("Pyro", "fuego", 6)
r2 = RobotLucha("Bicho", "planta", 5)
r3 = RobotLucha("Gotita", "agua", 8)
campeon = torneo([r1, r2, r3])
print("Campeón:", campeon.nombre, "| victorias:", campeon.victorias)

e1 = RobotLucha("Uno", "fuego", 5)
e2 = RobotLucha("Dos", "fuego", 5)
e3 = RobotLucha("Tres", "planta", 4)
print("Campeón con empate:", torneo([e1, e2, e3]).nombre)
print("Torneo vacío:", torneo([]))

# Para pensar: RobotLucha.fuerzaMaxima = 20 cambia para TODOS los robots,
# porque modifica el atributo de la clase (y los robots que se creen después
# también van a usar 20 como tope). En cambio r1.fuerzaMaxima = 20 le crea
# una propiedad nueva SOLAMENTE a r1,los demás siguen con 10.
#
# Mini ejemplo:
#   RobotLucha.fuerzaMaxima = 20
#   r1.agregarFuerza(15)      #r1 puede subir hasta 20
#   r2.agregarFuerza(15)      # r2 también puede subir hasta 20
#
#   r1.fuerzaMaxima = 20      # ahora solo r1 tiene su propio valor
#   r2.agregarFuerza(15)      # r2 sigue frenado en 10
#
# Es el mismo error que muestra el apunte con r.maxVel = 15.