import os
from pathlib import Path

# ruta = os.getcwd()
# ruta = os.chdir('C:\\Users\\jiuribe\\Downloads\\test')
# ruta = os.mkdir('C:\\Users\\jiuribe\\Downloads\\test\\otra')
# archivo = open('otro_archivo.txt')
# print(archivo.read())

ruta = 'C:\\Users\\jiuribe\\Documents\\Cursos\\Python1\\Dia6\\prueba.txt'
elemento = os.path.basename(ruta)
# elemento = os.path.dirname(ruta)
# elemento = os.path.split(ruta)
print(elemento)

# os.rmdir('C:\\Users\\jiuribe\\Downloads\\test\\otra')

# ruta = open('C:\\Users\\jiuribe\\Downloads\\test\\otro_archivo.txt')
# print(ruta.read())

carpeta = Path('C:/Users/jiuribe/Downloads/test')
archivo = carpeta / 'otro_archivo.txt'

mi_archivo = open(archivo)
print(mi_archivo.read())
