import os
import shutil
from send2trash import send2trash

print(os.getcwd())
archivo = open('curso.txt', 'w')
archivo.write('Texto de prueba')
archivo.close()

print(os.listdir())

# shutil.move('curso.txt', 'C:\\Users\\jiuribe\\Desktop')

# Enviar un archivo a la papelera
send2trash("curso.txt")

ruta = 'C:\\Users\\jiuribe\\Documents\\Cursos\\Python1'

for carpeta, subcarpeta, archivo in os.walk(ruta):
    print(f"En la carpeta: {carpeta}")
    print(f"Las subcarpetas son:")
    for sub in subcarpeta:
        print(f"\t{sub}")
        print('Los archivos son:')
        for arch in archivo:
            if arch.startswith('mod'):
                print(f"\t{arch}")
    print('\n')