"""
Los tuples son similares a las listas / diccionarios pero se usan porque consumen menos memoria a la hora de ejecutarse
"""
mi_tuple = (1, 2, (10, 20), 4)
# mi_tuple = 1,2,3,4
# Los tuples no son unmutables
# mi_tuple[0] = 5

mi_tuple = list( mi_tuple )
mi_tuple = tuple( mi_tuple )

print( type(mi_tuple) )
print( mi_tuple )
print( mi_tuple[0] )
print( mi_tuple[2][0] )

t = ( 1, 2, 3 )
x,y,z = t 

print( x, y, z )

t2 = ( 1, 2, 3, 1 )

print( "len " + str(len(t2)) )
print( "Count " + str(t2.count(1)) ) # Sirve para contar el n[umero de apariciones de un valor]
print( "Index " + str(t2.index(2)) )