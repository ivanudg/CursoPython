palabra = 'Python'
lista = []

for letra in palabra:
    lista.append(letra)
print(lista)

#--------------------------------------------------------
lista2 = [ letra for letra in palabra ]
print( lista2 )

#--------------------------------------------------------
lista3 = [ letra for letra in 'Python' ]
print( lista3 )

#--------------------------------------------------------
numeros = [ num for num in range( 0, 21, 2 ) ]
print(numeros)

#--------------------------------------------------------
numeros = [ num/2 for num in range( 0, 21, 2 ) ]
print(numeros)

#--------------------------------------------------------
# Si solo se usara IF es esta sintexis
numeros = [ num for num in range( 0, 21, 2 ) if num*2 > 10 ]
print(numeros)

#--------------------------------------------------------
# Si se usa IF y ELSE es esta sintexis
numeros = [ num if num*2 > 10 else 'no' for num in range( 0, 21, 2 ) ]
print(numeros)

#--------------------------------------------------------
pies = [ 10, 20, 30, 40, 50 ]
metros = [ round(num/3.291,2) for num in pies ]
print( metros )