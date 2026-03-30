from random import *

palabras = ['Mono', 'Juguete', 'Zapato', 'Villano', 'Panadero', 'Dinosaurio', 'Helipuerto', 'Tiburon']
letras_correctas = []
letras_incorrectas = []
intentos = 6
aciertos = 0
juego_terminado = False

def get_palabra( lista_palabras ):
    palabra = choice( lista_palabras )
    letras_unicas = len( set( palabra ) )

    return palabra.lower(), letras_unicas

def pedir_letra():
    letra = ''
    es_valida = False
    abecedario= 'abcdefghijklmnñopqrstuvwxyz'

    while not es_valida:
        letra = input('Elige una letra: ').lower()
        if letra in abecedario and len(letra) == 1:
            es_valida = True
            break
        else:
            print('No has elegido una letra correcta.')
    return letra

def mostrar_tablero( palabra ):
    lista_oculta = []
    for letra in palabra:
        if letra in letras_correctas:
            lista_oculta.append(letra)
        else:
            lista_oculta.append('_')
    print(' '.join( lista_oculta ))

def perder():
    print( 'Te has quedado sin vidas' )
    print( f'La palabra oculta era {palabra}' )
    return True

def ganar( palabra ):
    mostrar_tablero( palabra )
    print('Felicitaciones, has encontrado la palabra!!!!')
    return True


def chequear_letra( letra_elegida, palabra_oculta, vidas, coincidencias ):
    fin = False
    #print( letra_elegida, palabra_oculta )
    if letra_elegida in palabra_oculta and letra_elegida not in letras_correctas:
        letras_correctas.append( letra_elegida )
        coincidencias += 1
    elif letra_elegida in palabra_oculta and letra_elegida in letras_correctas:
        print('Ya has encontrado esa letra. Intenta con otra diferente.')
    else:
        letras_incorrectas.append( letra_elegida )
        vidas -= 1

    if vidas == 0:
        fin = perder()
    elif coincidencias == letras_unicas:
        fin = ganar( palabra_oculta )

    return vidas, fin, coincidencias

# Ejecución del programa
palabra, letras_unicas = get_palabra( palabras )
while not juego_terminado:
    print('\n' + '*' * 20 + '\n')
    #print( palabra )
    mostrar_tablero( palabra )
    print('\n')
    print( f'Letras incorrectas: { '-'.join( letras_incorrectas ) }' )
    print(f'Vidas: { intentos }')
    print('\n' + '*' * 20 + '\n')
    letra = pedir_letra()

    intentos, terminado, aciertos = chequear_letra( letra, palabra, intentos, aciertos )

    juego_terminado = terminado