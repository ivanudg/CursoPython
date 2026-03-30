class Vaca():

    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        print(self.nombre + " dice muuu")

class Obeja():

    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        print(self.nombre + " dice beee")

vaca1 = Vaca("Aurora")
obeja1 = Obeja("Nube")

# vaca1.hablar()
# obeja1.hablar()

animales = [vaca1, obeja1]

# Se ejcuta el polimorfismo llamando una funcion que se llama igual en diferentes objetos
# for animal in animales:
#     animal.hablar()

def animal_habla( animal ):
    animal.hablar()

animal_habla( vaca1 )
animal_habla( obeja1 )