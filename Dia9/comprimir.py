import zipfile
import shutil

# Comprimir archivos zipfile
#mi_zip = zipfile.ZipFile('archivo_comprimido.zip', 'w')
#mi_zip.write('mi_texto_A.txt')
#mi_zip.write('mi_texto_B.txt')
#mi_zip.close()

# Descomprimir archivos zipfile
#zip_abierto = zipfile.ZipFile('archivo_comprimido.zip', 'r')
#zip_abierto.extractall()

# Comprimir archivos shutil
#carpeta_origen = 'C:\\Users\\jiuribe\\Documents\\'
#archivo_destino = 'todo_comprimido'
#shutil.make_archive(archivo_destino, 'zip', carpeta_origen)


# Descomprimir archivos shutil
shutil.unpack_archive('todo_comprimido.zip', 'Extracion_terminada', 'zip')
#shutil.unpack_archive('Proyecto_Dia_9.zip.zip', 'Proyecto_Dia_9', 'zip')