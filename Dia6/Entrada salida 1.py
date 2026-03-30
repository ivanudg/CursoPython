mi_archivo = open( 'prueba.txt', encoding='utf8' )

# una_linea = mi_archivo.readline()
# print( una_linea )
# una_linea = mi_archivo.readline()
# print( una_linea )
# #print( una_linea.rstrip() )
# una_linea = mi_archivo.readline()
# print( una_linea )

# for l in mi_archivo:
#     print(f'Aquí dice: { l }')

todas = mi_archivo.readlines()

print( todas )

mi_archivo.close()