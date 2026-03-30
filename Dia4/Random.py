from random import *

aleatorio = randint( 1, 50 )
print(aleatorio)

#--------------------------------------
aleatorio2 = round(uniform( 1, 5 ), 2)
print(aleatorio2)

#--------------------------------------
# este metdo regresa un numero aleatorio entro 0 y 1
aleatorio3 = random()
print(aleatorio3)

#--------------------------------------
colores = [ 'azul', 'rojo', 'verde', 'amarillo' ]
aleatorio4 = choice( colores )
print(aleatorio4)

#--------------------------------------
# Ordena de manera aleatoria los elementos de una lista
numeros = list( range( 5, 50, 5 ) )
shuffle(numeros)
print(numeros)