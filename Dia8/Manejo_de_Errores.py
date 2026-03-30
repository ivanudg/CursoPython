def suma():
    n1 = int(input('Número 1: '))
    n2 = int(input('Número 2: '))
    print('Gracias por sumar' + n1)

def pedir_numero():
    while True:
        try:
            numero = int(input("Dame un número: "))
        except:
            print("Ese no es un número")
        else:
            print(f"Ingresaste el número {numero}")
            break
    print("Gracias")

pedir_numero()

try:
    # Código que queremos probar
    suma()
except TypeError:
    # Código a ejecutar si hay algun error
    print("Estás intentado concatenar tipos distintos")
except ValueError:
    print("Ese no es un número")
else:
    # Código que quiero que se ejecute si no hay un error
    print('Hiciste todo bien')

finally:
    # Código que se va a ejecutar de todos modos
    print('Eso fue todo')
