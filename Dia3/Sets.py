# Los sets si admiten Tuples pero no admiten listas ni diccionarios
# Los tuples los acepta ya que son inmutables y los set también
mi_set = set( [1, 2, 3, 4, 4, 5, (1, 2,3 )] )
#mi_set = { 1, 2, 3, 4, 5 }

print( type(mi_set) )
print( mi_set )
print( len(mi_set) )
print( 2 in mi_set )

# Los sets no permiten acceder por indices ni tampoco se puede cambiar los datos 
# print( mi_set[0] ) 
# mi_set[0] = 5

s1 = { 1, 2, 3 }
s2 = { 3, 4, 5 }
s3 = s1.union( s2 )

print( s3 )

s4 = { 1, 2, 3 }
s4.add( 4 )
s4.remove( 3 )
# Esté método también remueve datos del set pero no manda error si no existe el elemento a eliminar a diferencia de remove
s4.discard( 6 )
# Pop elimina un elemento del Set pero de forma aleatoria
s4.pop()
s4.clear()

print( s4 )