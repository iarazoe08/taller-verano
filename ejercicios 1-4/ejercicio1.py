# 1. Crear la clase Perro, con los atributos color, nombre, edad, raza.
# Crear el constructor que recibe color, nombre y raza. La edad por defecto es 0.
# Crear un método que imprima todos los atributos.
# Crear un método de instancia felizCumple, que aumenta la edad en 1.

class Perro:
    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0

    def mostrar(self):
        print("Nombre:", self.nombre)
        print("Color:", self.color)
        print("Raza:", self.raza)
        print("Edad:", self.edad)

    def felizCumple(self):
        self.edad = self.edad + 1


# Prueba
perro1 = Perro("Blanco", "Maki", "Dogo")
perro1.mostrar()
perro1.felizCumple()
print("Edad después del cumple:", perro1.edad)

# Martu: Perfecto!