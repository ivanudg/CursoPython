class Animal():

    def __init__(self, edad, color):
        self.edad = edad
        self.color = color

    def nacer(self):
        print("Este animal ha nacido")

    def hablar(self):
        print("Este animal emite un sonido")


class Pajaro(Animal):

    def __init__(self, edad, color, altura_vuelo):
        self.edad = edad
        self.color = color
        self.altura_vuelo = altura_vuelo
    def hablar(self):
        print("Pio")

    def volar(self, metros):
        print(f'El pajaro vuela {metros} metros')

# print(Pajaro.__bases__)
# print(Animal.__subclasses__())

# piolin = Pajaro(2,'amarillo')
# piolin.nacer()
# print(piolin.color)

piolin = Pajaro(3, 'amarillo', 60)
# Métodos heredados
piolin.nacer()
# Métodos heredados y modificados
piolin.hablar()
# Métodos nuevos
piolin.volar(100)

# Clase animal
mi_animal = Animal(15, 'rojo')