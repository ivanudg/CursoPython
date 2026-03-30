import os
from pathlib import Path
from shutil import rmtree

pathBase = Path(Path.home(), Path(os.getcwd()))
pathRecetas = Path(pathBase, Path('Recetas'))
id_menus = '123456'
menus = {
    '1': 'Leer receta',
    '2': 'Crear receta',
    '3': 'Crear categoría',
    '4': 'Eliminar receta',
    '5': 'Eliminar categoría',
    '6': 'Finalizar programa'
}
id_menu_s = 0
categorias = []
finalizar = False


def obtiene_categorias(path_recetas):
    return os.listdir(path_recetas)

#Muestra Menú de inicio.
def print_menu():
    print('\nSeleccione la opción de seada:')
    for idx, menu in menus.items():
        print(f'[{idx}] - {menu} ')


def select_menu():
    valid = False
    while not valid:
        menu = input('\nSeleccione un menu: ')
        if menu in id_menus:
            valid = True
            return menu
        else:
            print('El menú seleccionado no es correcto')


def bienvenida():
    cates = []
    os.system('cls')
    print('*' * 50)
    print('*' * 7 +' ¡Hola! bienvenido(a) al recetario. ' + '*' * 7)
    print('*' * 50)
    print(f'Las recetas se encuentran en {pathRecetas}\n')
    print('Estás son las categorías y cuantas recetas hay por cada una.')
    for cat in categorias:
        tot_files = os.listdir(Path(pathRecetas, cat))
        cates.append(f'{cat} ({len(tot_files)})')

    print(', '.join(cates))
    print('*' * 50)
    print_menu()


def seleccionar_categoria():
    cat_s = ''
    print('Categorías: ' + ', '.join(categorias) + '\n')
    valid = False
    while not valid:
        cat_s = input('Seleccione una categoría: ').strip()
        if cat_s in categorias:
            break
        else:
            print('Categoría incorrecta')
    return cat_s


def read_receta(cat_selec):
    valido = False
    recetas = os.listdir(Path(pathRecetas, cat_selec))

    if len(recetas) == 0:
        print('No hay recetas para esta categoría')
    else:
        print('Recetas: ' + ', '.join(recetas) + '\n')
        while not valido:
            receta = input('Ingresa el nombre de la receta a leer: ').strip()
            receta = Path(pathRecetas, cat_selec, receta)
            if os.path.exists(Path(receta)):
                valido = True
            else:
                print('Archivo incorrecto, favor de intentar de nuevo.')
        os.system('cls')
        archivo = open(receta)
        lineas = archivo.read()
        print(f'Receta: {receta.stem}\n')
        print(lineas)
        archivo.close()
    input('\nPreciona enter para regresar al menú principal.')


def create_receta(cat_selec):
    nombre_archivo = input('Ingresa el nombre del archivo: ') + '.txt'
    contenido = input('Ingresa la receta: ')
    archivo_final = Path(pathRecetas, cat_selec, nombre_archivo)
    archivo = open(archivo_final, 'w')
    archivo.write(contenido)
    archivo.close()
    print(f'\nReceta creada: {archivo_final.stem}\n')
    file = open(Path(archivo_final))
    texto = file.read()
    file.close()
    print(texto)
    input('\nPreciona enter para regresar al menú principal.')


def create_cate():
    cate = input('Ingresa el nombre de la categoría a crear: ')
    Path.mkdir(Path(pathRecetas, cate))
    if os.path.exists(Path(pathRecetas, cate)):
        print('Categoría creada correctamente')
    else:
        print('Error al crear la categoría, favor de intentar de nuevo')

    input('\nPreciona enter para regresar al menú principal.')


def delete_receta(cat_selec):
    valido = False
    path = Path(pathRecetas, cat_selec)
    recetas = os.listdir(path)

    if len(recetas) == 0:
        print('No hay recetas para esta categoría')
    else:
        print('Recetas: ' + ', '.join(recetas) + '\n')
        while not valido:
            receta = input('Ingresa el nombre de la receta a eliminar: ').strip()
            receta = Path(path, receta)
            if os.path.exists(Path(receta)):
                valido = True
            else:
                print('Archivo incorrecto, favor de intentar de nuevo.')
        os.remove(Path(receta))
        if not os.path.exists(receta):
            print('Receta eliminada correctamente\n')
        else:
            print('No fue posible eliminar la receta, intenta de nuevo por favor.\n')

    input('\nPreciona enter para regresar al menú principal.')


def delete_cate(cat_selec):
    validacion = input(f"Está segur que quiere eliminar la categoría {cat_selec}? S/N: ")
    if validacion == 'S':
        path = Path(pathRecetas, cat_selec)
        # os.rmdir(path)
        rmtree(Path(path))
        if os.path.exists(path):
            print('Error al eliminar la categoría')
        else:
            print('Se eliminó correctamente la categoría')
    else:
        print(f'Gracias, no se eliminará la categoría {cat_selec}')

    input('\nPreciona enter para regresar al menú principal.')


while not finalizar:
    categorias = obtiene_categorias(pathRecetas)
    bienvenida()
    id_menu_s = select_menu()
    match id_menu_s:
        case '1':
            os.system('cls')
            print(f'Menu: [1] - {menus['1']}\n')
            cs = seleccionar_categoria()
            read_receta(cs)
        case '2':
            os.system('cls')
            print(f'Menu: [2] - {menus['2']}\n')
            cs = seleccionar_categoria()
            create_receta(cs)
        case '3':
            os.system('cls')
            print(f'Menu: [3] - {menus['3']}\n')
            print(f'Categorias actuales: {', '.join(categorias)}\n')
            create_cate()
        case '4':
            os.system('cls')
            print(f'Menu: [4] - {menus['4']}\n')
            cs = seleccionar_categoria()
            delete_receta(cs)
        case '5':
            os.system('cls')
            print(f'Menu: [5] - {menus['5']}\n')
            cs = seleccionar_categoria()
            delete_cate(cs)
        case '6':
            print('¡Adios!')
            finalizar = True
        case _:
            print('Menú no válido')
