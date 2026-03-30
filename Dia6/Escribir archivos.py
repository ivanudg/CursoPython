#archivo = open('prueba1.txt', 'w') #Sobre escribe
archivo = open('prueba1.txt', 'a') # Agrega al final
# archivo.write('Hola\n')
# archivo.write('Mundo')
# archivo.write('''Hola
# Mundo !
# ''')
# archivo.writelines(['Hola', 'mundo', 'aquí', 'estoy'])

# lista = ['Hola', 'mundo', 'aquí', 'estoy!!!']
# for p in lista:
#     archivo.write(f'{p}\n')

archivo.write('Bienvenido')

archivo.close()
