# 6. Perros que comen, juegan y duermen
#
# Continuar con la clase Perro del ejercicio 5 (pero hacerlo en otro archivo!).
#
# a) Agregar dos atributos con valores entre 0 y 5: hambre, que arranca en 3 (0 es no hambriento, 5 es muy hambriento), y energia, que arranca en 5. Ninguno puede salirse de ese rango en ningún momento.
# b) Crear el método alimentar(cantidad), que disminuye el hambre en esa cantidad y devuelve la comida que sobró. Si el hambre queda en 0, imprime el nombre y "Estoy lleno!".
# c) Crear el método puedeJugar(), que devuelve True si tiene al menos 2 de energía y su hambre es menor a 5. Si no, devuelve False.
# d) Crear el método jugar(otroPerro). Si los dos pueden jugar, cada uno pierde 2 de energía y suma 1 de hambre, y el método devuelve True. Si alguno no puede, o si es el mismo perro, no cambia nada y devuelve False.
# e) Crear el método dormir(), que lleva la energía a 5 y suma 1 de hambre.
# f) Fuera de la clase, crear la función repartirComida(perros, porciones), que recibe una lista de perros y una cantidad de porciones. Las reparte de a una, siempre al perro que tenga más hambre en ese momento (si hay empate, al que está primero en la lista). Termina cuando no quedan porciones o cuando nadie tiene hambre, y devuelve las porciones que sobraron.

class Perro:
    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.vacunasRecibidas = []
        self.hambre = 3
        self.energia = 5

    def etapa(self):
        if self.edad < 1:
            return "cachorro"
        elif self.edad <= 7:
            return "adulto"
        else:
            return "mayor"

    def edadHumana(self):
        años = 0
        for i in range(1, self.edad + 1):
            if i == 1:
                años = años + 15
            elif i == 2:
                años = años + 9
            else:
                años = años + 5
        return años

    def felizCumple(self):
        antes = self.etapa()
        self.edad = self.edad + 1
        if self.etapa() != antes:
            print("Aviso:", self.nombre, "pasó a la etapa", self.etapa())

    def vacunar(self, vacuna):
        if vacuna in self.vacunasRecibidas:
            return False
        self.vacunasRecibidas.append(vacuna)
        return True

    def vacunasFaltantes(self):
        faltantes = []
        for vacuna in self.vacunasObligatorias:
            if vacuna not in self.vacunasRecibidas:
                faltantes.append(vacuna)
        return faltantes

    def mostrar(self):
        print(self.nombre + " (" + self.raza + ", " + self.color + ")")
        print("Edad:", self.edad, "(" + str(self.edadHumana()) + " en años humanos)")
        print("Etapa:", self.etapa())
        print("Le faltan", len(self.vacunasFaltantes()), "vacunas obligatorias")

    def alimentar(self, cantidad):
        comida = cantidad
        if comida > self.hambre:
            comida = self.hambre
        self.hambre = self.hambre - comida
        if self.hambre == 0:
            print(self.nombre, "Estoy lleno!")
        return cantidad - comida

    def puedeJugar(self):
        if self.energia >= 2 and self.hambre < 5:
            return True
        else:
            return False

    def jugar(self, otroPerro):
        if self == otroPerro:
            return False
        if self.puedeJugar() == False or otroPerro.puedeJugar() == False:
            return False
        self.energia = self.energia - 2
        self.hambre = self.hambre + 1
        otroPerro.energia = otroPerro.energia - 2
        otroPerro.hambre = otroPerro.hambre + 1
        return True

    def dormir(self):
        self.energia = 5
        self.hambre = self.hambre + 1
        if self.hambre > 5:
            self.hambre = 5


def repartirComida(perros, porciones):
    while porciones > 0 and len(perros) > 0:
        pos_mas = 0
        i = 1
        while i < len(perros):
            if perros[i].hambre > perros[pos_mas].hambre:
                pos_mas = i
            i = i + 1
        if perros[pos_mas].hambre == 0:
            break
        perros[pos_mas].alimentar(1)
        porciones = porciones - 1
    return porciones


# Pruebas
# Pruebas
Lisa = Perro("marrón", "Lisa", "pastor alemán")
maki = Perro("blanco", "Maki", "Dogo")

maki.mostrar()
print("Sobra de alimentar(5):", maki.alimentar(5))
print("Hambre Maki:", maki.hambre, "| Energía Maki:", maki.energia)
print("Puede jugar Maki:", maki.puedeJugar(), "| Puede jugar Lisa:", Lisa.puedeJugar())
print("Juegan:", maki.jugar(Lisa))
print("Después de jugar -> Maki:", maki.hambre, maki.energia, "| Lisa:", Lisa.hambre, Lisa.energia)
print("Maki juega con sí mismo:", maki.jugar(maki))
maki.dormir()
print("Después de dormir -> Maki:", maki.hambre, maki.energia)
print("Porciones sobrantes:", repartirComida([maki, Lisa], 4))
print("Hambres finales -> Maki:", maki.hambre, "| Lisa:", Lisa.hambre)