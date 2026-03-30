from random import randint

num_jugador = 0
intentos = 0
numero = randint( 1, 100 )
nombre = input("Ingresa tu nombre:")

print( f"Bueno {nombre}, he pensado un número entre el 1 y 100, y tienes solo ocho intentos para adivinar cuál crees que es el número" )

while intentos < 8:
    intentos += 1
    num_jugador = int(input( "Adivina el número:" ))

    if num_jugador < 0 or num_jugador > 100:
        print("Has elegido un número qe no es permitido")
    elif num_jugador < numero:
        print("Tu respuesta es incorrecta, has elegido un número menor al que ha pensado el programa")
    elif num_jugador > numero:
        print("Tu respuesta es incorrecta, has elegido un número mayor al que ha pensado el programa")
    else:
        print( f"Has acertado al número secreto { num_jugador } en { intentos } intentos" )
        break
    
if num_jugador != numero:
    print(f"Lo siento se han agotado los intentos, el número secreto era { numero }")