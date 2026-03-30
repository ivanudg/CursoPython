"""
Generador de turnos
"""


def turno_perf():
    """ Genera los turnos para perfumería """
    for i in range(1, 1000):
        yield f"P - {i}"


def turno_farm():
    """ Genera los turnos para farmacia """
    for i in range(1, 1000):
        yield f"F - {i}"


def turno_cosm():
    """ Genera los turnos para cosmética"""
    for i in range(1, 1000):
        yield f"C - {i}"


p = turno_perf()
f = turno_farm()
c = turno_cosm()

def decora_saludo(tipo_turno):

    print("\n" + "*" * 23)
    print("Su número es: ")

    match tipo_turno:
        case 'P':
            print(next(p))
        case 'F':
            print(next(f))
        case 'C':
            print(next(c))
        case _:
            print('No selecciono una opción válida.')

    print("Aguarde y será atendido")
    print("*" * 23 + "\n")
