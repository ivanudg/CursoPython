mi_lista = ['a','b','c']
mi_lista2 = ['d', 'e', 'f']
mi_lista3 = mi_lista + mi_lista2
otra_lista = [ 'hola', 55, 6.1 ]
lista = [ 'g', 'o', 'b', 'm', 'c' ]

#resultado = len( mi_lista )
resultado = mi_lista[0:]

#En listas si se puede muta el dat
#mi_lista3[0] = "Alfa"
mi_lista3.append("g")
eliminado = mi_lista3.pop(0)

lista.sort()
#lista.reverse()

redes = [ "Youtube", "Facebook", "Twitter", "WhatsApp" ]
redes.sort()

print( type(mi_lista) )
print( type(otra_lista) )
print( resultado )
print( mi_lista )
print( mi_lista2 )
print( mi_lista3 )
print( len(mi_lista3) )
print( eliminado )
print( lista )
print( redes )