import requests
import urllib3

# --- SOLUCIÓN ROBUSTA SSL ---
# 1. Desactivar advertencias visuales en la consola
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 2. Guardar la función original para no perderla
original_request = requests.Session.request

# 3. Crear una nueva función que siempre ponga verify=False
def patched_request(self, *args, **kwargs):
    kwargs['verify'] = False
    return original_request(self, *args, **kwargs)

# 4. Sobrescribir el método de la librería
requests.Session.request = patched_request
# ----------------------------

import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import datetime
import wikipedia
from wikipedia import languages

# Opciones de Voz / Idioma
id1 = 'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_ES-MX_SABINA_11.0'
id2 = 'HKEY_LOCAL_MACHINE\SOFTWARE\Microsoft\Speech\Voices\Tokens\TTS_MS_EN-US_ZIRA_11.0'

# Escuchar nuestro microfono y devolver el audio como texto
def transforar_audio_texto():

    # Almacenar el recognizer en varibale
    r = sr.Recognizer()

    # Configurar el microfono
    with sr.Microphone() as origen:

        # Tiempo de espera
        r.pause_threshold = 0.8

        # Informar que comezó la grabación
        print('Ya puedes hablar')

        # Guardar lo que escuche como auidio
        audio = r.listen(origen)

        try:
            # Esto imprimirá todos los métodos que empiezan con 'recognize_'
            #print([method for method in dir(r) if method.startswith('recognize_')])

            # Buscar en google lo que haya escuchado
            pedido = r.recognize_google(audio, language='es-MX')

            # Prueba de que pudo ingresar
            print(f"Dijiste: {pedido}")

            # Devolver a pedido
            return pedido

        # En caso de que no comprenda el audio
        except sr.UnknownValueError:

            # Prueba de que no comprendio el audio
            print('Ups, no entendí')

            # Devolver error
            return "Sigo esperando"

        # En caso de no poder resolver el pedido
        except sr.RequestError:

            # Prueba de que no comprendio el audio
            print('Ups, no hay servicio')

            # Devolver error
            return "Sigo esperando"

        # Error inesperado
        except:

            # Prueba de que no comprendio el audio
            print('Ups, algo ha salido mal')

            # Devolver error
            return "Sigo esperando"

# Función para que el asistente pueda ser escuchado
def hablar(mensaje):

    # Encender el motor de pyttsx3
    engine = pyttsx3.init()
    engine.setProperty('voice', id1)

    # Pronunciar mensaje
    engine.say(mensaje)
    engine.runAndWait()

# Informar el día de la semana
def pedir_dia():
    # Crear variable con datos de hoy
    dia = datetime.date.today()
    print(dia)

    # Variable para el día de la semana
    dia_semana = dia.weekday()
    print(dia_semana)

    # Diccionario de días
    calendario = {0: 'Lunes', 1: 'Martes', 2: 'Miércoles', 3: 'Jueves', 4: 'Viernes', 5: 'Sábado', 6: 'Doming'}
    print(calendario[dia_semana])

    # Decir el día de la semana
    hablar(f'Hoy es {calendario[dia_semana]}')

# Informar que hora es
def pedir_hora():

    # Variable con datos de la hora
    hora = datetime.datetime.now()
    hora = f'En este momento son las {hora.hour} horas con {hora.minute} minutos y {hora.second} segundos'
    print(hora)

    # Decir la hora
    hablar(hora)

# Saludo inicial
def saludo_inicial():

    # Variable con datos de hora
    hora = datetime.datetime.now()
    if hora.hour < 6 or hora.hour > 20:
        momento = 'Buenas noches'
    elif 6 <= hora.hour < 13:
        momento = 'Buenos días'
    else:
        momento = 'Buenas tardes'

    # Decir el saludo
    hablar(f'{momento} soy Jarvis, tu asistente personal. Por favor dime en que te puedo ayudar')

# Función central del asisitente
def pedir_cosas():
    # Activar saludo inicial
    saludo_inicial()

    # Variable de corte
    comenzar = True

    # Loop Central
    while comenzar:

        # Activar micro y guardar el pedido en un string
        pedido = transforar_audio_texto().lower()

        if 'abrir youtube' in pedido:
            hablar('Con gusto estoy abriendo youtube')
            webbrowser.open('https://www.youtube.com/')
            continue
        elif 'abrir navegador' in pedido:
            hablar('Claro estoy en eso')
            webbrowser.open('https://www.google.com')
            continue
        elif 'qué día es hoy' in pedido:
            pedir_dia()
            continue
        elif 'qué hora es' in pedido:
            pedir_hora()
            continue
        elif 'busca en wikipedia' in pedido:
            hablar('Buscando en Wikipedia')
            pedido = pedido.replace('busca en wikipedia', '').strip()
            wikipedia.set_lang('es')
            resultado = wikipedia.summary(pedido, sentences=1)
            hablar(f'Wikipedia dice lo siguiente: {resultado}')
            continue
        elif 'busca en internet' in pedido:
            hablar('Estoy en eso')
            pedido = pedido.replace('busca en internet', '').strip()
            pywhatkit.search(pedido)
            hablar('Esto es lo que he encontrado')
            continue
        elif 'reproducir' in pedido:
            hablar('Buena idea ya comienzo a reproducirlo')
            pywhatkit.playonyt(pedido)
            continue
        elif 'broma' in pedido:
            hablar(pyjokes.get_joke('es'))
            continue
        elif 'precio de las acciones' in pedido:
            accion = pedido.split('de')[-1].strip()
            cartera = {
                'apple': 'APPL',
                'amazon':'AMZN',
                'google':'GOOGL'
            }
            try:
                accion_buscar = cartera[accion]
                accion_buscar = yf.ticker(accion_buscar)
                precio_actual = accion_buscar.info['regularMarketPrice']
                hablar(f'La encontré, el precio de {accion_buscar} es {precio_actual}')
                continue
            except:
                hablar('Perdón pero no la he encontrado')
                continue
        elif 'adiós' in pedido:
            hablar('Me voy a descansar, cualquier cosa me avisas')
            break

pedir_cosas()
