"""
Archivo que controla el programa de turnos
"""
import numeros


def turno():
    print("Bienvenido a farmacia Python")
    while True:
        print("(P) Perfumería\n(F) Farmacia\n(C) Cosmética")
        try:
            mi_departamento = input("Elija el departamento: ").upper()
            ["P", "F", "C"].index(mi_departamento)
        except ValueError:
            print("Esa no es una opción válida")
        else:
            break

    numeros.decora_saludo(mi_departamento)


def inicio():
    while True:
        turno()
        try:
            otro_turno = input("¿Quieres obtener otro turno? (S/N):").upper()
            ["S", "N"].index(otro_turno)
        except ValueError:
            print("Esa no es una opción válida")
        else:
            if otro_turno == "N":
                print("Gracias por su visita")
                break


inicio()