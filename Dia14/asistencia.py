import sys
try:
    import pkg_resources
except ImportError:
    import pip._vendor.pkg_resources as pkg_resources
    sys.modules["pkg_resources"] = pkg_resources

import cv2
import face_recognition as fr
import os
import numpy
from datetime import datetime

# Crear BD
ruta = 'Empleados'
mis_imagenes = []
nombres_empleados = []
lista_empleados = os.listdir(ruta)

for nombre in lista_empleados:
    #imagen_actual = cv2.imread(os.path.join(ruta, nombre))
    imagen_actual = cv2.imread(f'{ruta}/{nombre}')
    mis_imagenes.append(imagen_actual)
    nombres_empleados.append(os.path.splitext(nombre)[0])

    #print(imagen_actual)
    #print('*'*25)
    #print(mis_imagenes)

print(nombres_empleados)

# Codificar imágenes
def codificar(imagenes):
    # Una lista nueva
    lista_codificada = []
    # Pasar todas las imágenes a RGB
    for imagen in imagenes:
        # Codificar a RGB
        imagen = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)
        # Codificar
        codificado = fr.face_encodings(imagen)[0]
        # Agregar a la lista
        lista_codificada.append(codificado)
    # Devolver lista codificada
    return lista_codificada

# Registrar los ingresos
def registrar_ingresos(persona):
    f = open('registro.csv', 'r+')
    lista_datos = f.readlines()
    nombres_registro = []
    for linea in lista_datos:
        ingreso = linea.split(',')
        nombres_registro.append(ingreso[0])

    if persona not in nombres_registro:
        ahora = datetime.now()
        string_ahora = ahora.strftime('%H:%M:%S')
        f.write(f'\n{persona},{string_ahora}')
        f.close()

lista_empleados_codificada = codificar(mis_imagenes)

# Tomar una imagen de cámara web
captura = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Leer la imagen de la cámara
exito, imagen = captura.read()

if not exito:
    print('No se ha podido tomar la captura')
else:
    # Reconocer cara en captura
    cara_captura = fr.face_locations(imagen)
    # Codificar la cara capturada
    cara_captura_codificada = fr.face_encodings(imagen, cara_captura)
    # Buscar coincidencias
    for caracodif, caraubic in zip(cara_captura_codificada, cara_captura):
        coincidencias = fr.compare_faces(lista_empleados_codificada, caracodif)
        distanicas = fr.face_distance(lista_empleados_codificada, caracodif)

        print(distanicas)

        indice_coincidencia = numpy.argmin(distanicas)
        # Mostrar coincidencias
        if distanicas[indice_coincidencia] > 0.6:
            print('No coincide con ninguno de nuestrosempleados')
        else:
            # Buscar el nombre del empleado encontrado
            nombre = nombres_empleados[indice_coincidencia]
            # Variables
            y1,x2, y2, x1 = caraubic
            cv2.rectangle(imagen, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.rectangle(imagen, (x1, y2 - 35), (x2, y2), (0, 255, 0), cv2.FILLED)
            cv2.putText(imagen, nombre, (x1 + 6, y2 - 6), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 2 )
            registrar_ingresos(nombre)
            # Mostrar la imagen obtenida
            cv2.imshow('Imagen Web', imagen)
            # Mantener ventana abierta
            cv2.waitKey(0)