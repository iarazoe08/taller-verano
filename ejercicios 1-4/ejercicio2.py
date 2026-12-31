# 2. Agregar el atributo hambre, que va a tener un valor entre 0 y 5.
# 0 es no hambriento, 5 es muy hambriento. Cuando se crea, arranca en nivel 3.
# Crear un método de instancia alimentar, que reciba una cantidad de comida
# y disminuya el hambre en esa cantidad. Si el hambre llega a 0, imprimir "Estoy lleno!".

class Perro:
    def __init__(self, color, nombre, raza):
        self.color = color
        self.nombre = nombre
        self.raza = raza
        self.edad = 0
        self.hambre = 3

    def mostrar(self):
        print("Nombre:", self.nombre)
        print("Color:", self.color)
        print("Raza:", self.raza)
        print("Edad:", self.edad)
        print("Hambre:", self.hambre)

    def felizCumple(self):
        self.edad = self.edad + 1

    def alimentar(self, cantidad):
        self.hambre = self.hambre - cantidad
        if self.hambre <= 0:
            self.hambre = 0
            print("Estoy lleno!")


# Prueba
perro1 = Perro("Marrón", "Lisa", "Pastor Alemán")  
perro1.mostrar()
perro1.alimentar(2)
print("Hambre:", perro1.hambre)
perro1.alimentar(15)
print("Hambre:", perro1.hambre)

#No se si esta bien pero lo segui con el primero asi tenia mas sentido 

# Martu: Así está perfecto!! Este ejercicio es una continuación del anterior! :)