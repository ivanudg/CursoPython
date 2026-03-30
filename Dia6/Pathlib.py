from pathlib import Path, PureWindowsPath

carpeta = Path('C:/Users/jiuribe/Downloads/test/otro_archivo.txt')

# print( carpeta.read_text() )
# print( carpeta.name ) # Obtiene nombre del archivo
# print( carpeta.suffix ) # Obtiene extensión del archivo
print( carpeta.stem ) # Obtiene el nombre sin extensión del archivo

if not carpeta.exists():
    print('Este archivo no existe')
else:
    print('Genial, existe')

ruta_windos = PureWindowsPath( carpeta )
print( ruta_windos )