import os
import re
import time
import datetime
from pathlib import Path
import math

from Dia3.Index import resultado
inicio = time.time()
ruta = 'C:\\Users\\jiuribe\\OneDrive - Indra\\Cursos\\Python\\Proyecto_Dia_9\\Mi_Gran_Directorio'
patron = re.compile(r'N\D{3}-\d{5}')
hoy = datetime.date.today()
series = []
archivos_encontrados = []

def buscar_numero(archivo, patron):
    file = open(archivo, 'r')
    texto = file.read()
    if re.search(patron, texto):
        return re.search(patron, texto)
    else:
        return ''

def crear_listas():
    for carpetas, subcarpetas, archivo in os.walk(ruta):
        for a in archivo:
            resultado = buscar_numero(Path(carpetas, a), patron)
            if resultado != "":
                series.append(resultado.group())
                archivos_encontrados.append(a.title())

def print_resultados():
    idx = 0
    print('-'*50)
    print(f'Fecha de búsqueda: {hoy.day}/{hoy.month}/{hoy.year}')
    print('\n')
    print('ARCHIVO\t\t\tNO. SERIE')
    print('-'*14+'\t'+'-'*10)
    for archivo in archivos_encontrados:
        print(f'{archivo}\t{series[idx]}')
        idx+=1
    print('\n')
    print(f'Números encontrados: {len(series)}\n')
    fin = time.time()
    duracion = fin-inicio
    print(f'Duración de la búsqueda: {math.ceil(duracion)} segundos')
    print('-' * 50)


crear_listas()
print_resultados()