import os
from random import *
class Persona():
     def __init__(self, nombre, apellido):
         self.nombre = nombre
         self.apellido = apellido

class Cliente( Persona ):
    def __init__(self, nombre, apellido, numero_cuenta, balance = 0 ):
        # self.nombre = nombre
        # self.apellido = apellido
        # Para no volver a definirlos se puede usar la declaración super
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance = balance

    def __str__(self):
        return (f'Nombre: { self.nombre } { self.apellido } \n'
                f'Número de cuenta: { self.numero_cuenta } \n'
                f'Balance: ${ self.balance } \n')
    def depositar(self, cantidad ):
        self.balance += cantidad
        print(f'Tu nuevo saldo es de { self.balance }')
    def retirar(self, cantidad):
        if self.balance >= cantidad:
            self.balance -= cantidad
        else:
            print(f'No es posible retirar la cantidad deseada { cantidad }')
        print(f'Tu saldo es de {self.balance}')


id_menus = '1234'
menus = {
    '1': 'Depositar',
    '2': 'Retirar',
    '3': 'Salir'
}
def select_menu():
    valid = False
    print('\n Seleccione la opción deseada: ')
    for idx, menu, in menus.items():
        print(f'[{idx}] - {menu}')
    while not valid:
        menu = input('\n Seleccione una opción: ')
        if menu in id_menus:
            valid = True
            return menu
        else:
            print('El menú seleccionado no es correcto')
def crear_cliente():
    nombre_cl = input('Ingrese su nombre: ')
    apellido_cl = input('Ingrese su apellido(s): ')
    numero_cuenta = input('Ingrese su número de cuenta: ')

    cliente = Cliente( nombre_cl, apellido_cl, numero_cuenta )

    return cliente

def header():
    os.system('cls')
    print('*' * 40)
    print('*' * 7 + ' Bienvenido - Banco IvaMex ' + '*' * 7)
    print('*' * 40)

def inicio():
    finalizar = False
    header()
    mi_cliente = crear_cliente()
    print(mi_cliente)

    while not finalizar:
        menu = select_menu()
        match menu:
            case '1':
                print('*' * 40)
                print('Depositos')
                print('*' * 40)
                cantidad = int(input('Ingresa la cantidad a depositar: '))
                mi_cliente.depositar(cantidad)
            case '2':
                print('*' * 40)
                print('Retiros')
                print('*' * 40)
                print(f'Tu saldo es de: {mi_cliente.balance} \n')
                cantidad = int(input('Ingresa la cantidad a retirar: '))
                mi_cliente.retirar(cantidad)
            case '3':
                print('Hasta luego')
                finalizar = True
            case _:
                print("Ingrese un menu correcto.")

inicio()