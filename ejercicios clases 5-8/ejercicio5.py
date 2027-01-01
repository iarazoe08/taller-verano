# 5. Perro con ficha veterinaria
#
# Crear la clase Perro, con los atributos color, nombre, raza, edad y vacunasRecibidas.
#
# a) Crear el constructor, que recibe color, nombre y raza. La edad arranca en 0 y vacunas arranca como una lista vacía.
# b) Crear el atributo vacunasObligatorias, con la lista ["rabia", "moquillo", "parvovirus"]. ¿Es de clase o de instancia este atributo?
# c) Crear el método etapa(), que devuelve "cachorro" si tiene menos de 1 año, "adulto" si tiene entre 1 y 7, y "mayor" si tiene 8 o más.
# d) Crear el método edadHumana(), que devuelve la edad equivalente en años humanos: el primer año vale 15, el segundo vale 9, y cada uno de los siguientes vale 5. Un perro de 0 años tiene 0 años humanos.
# e) Crear el método felizCumple(), que aumenta la edad en 1. Si con ese cumpleaños cambió de etapa, además imprime un aviso.
# f) Crear el método vacunar(vacuna). Si el perro no tenía esa vacuna, la agrega a su lista y devuelve True. Si ya la tenía, no la repite y devuelve False.
# g) Crear el método vacunasFaltantes(), que devuelve una lista con las vacunas obligatorias que todavía no tiene.
# h) Crear el método mostrar(), que imprime la ficha completa, con este formato:
# Luna (caniche, negro)
# Edad: 3 (29 en años humanos)
# Etapa: adulto
# Le faltan 2 vacunas obligatorias
#
# Para pensar: ¿Qué pasaría si vacunasRecibidas también fuera de clase?

class Perro:
    vacunasObligatorias = ["rabia", "moquillo", "parvovirus"]

    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.vacunasRecibidas = []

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


# Prueba
Maki = Perro("Blanco", "Maki", "Dogo")
for i in range(3):
    Maki.felizCumple()
Maki.vacunar("rabia")
Maki.mostrar()

# Para pensar: si vacunasRecibidas también fuera de clase (arriba, al lado de
# vacunasObligatorias), todos los perros compartirían LA MISMA lista. Entonces
# si vacuno a Luna con "rabia", a Toby también le aparecería "rabia" aunque
# nunca lo vacunaron, y vacunar("rabia") en Toby devolvería False.
#
# Mini ejemplo de lo que pasaría:
#   vacunasRecibidas = []                       # de clase (MAL)
#   luna.vacunasRecibidas.append("rabia")
#   print(toby.vacunasRecibidas)                # ['rabia'] -> se mezclan
#
# Por eso va en __init__ con self.vacunasRecibidas = []: cada perro tiene su
# propia lista. En cambio vacunasObligatorias sí es de clase, porque es la
# misma lista para todos los perros.