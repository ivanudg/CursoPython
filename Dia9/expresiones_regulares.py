import re

texto = "Si necesitas ayuda llama al (658)-598-9977 las 24 horas al servicio de ayuda online"
palabra = 'ayuda' in texto
print(palabra)

patron = 'ayuda'
busqueda = re.search(patron, texto)
print(busqueda)
print(busqueda.span())
print(busqueda.start())
print(busqueda.end())

busqueda2 = re.findall(patron, texto)
print(busqueda2)
print(len(busqueda2))
for hallazo in re.finditer(patron, texto):
    print(hallazo.span())

texto2 = "llama al 564-525-6588 ya mismo"
patron2 = r'\d\d\d-\d\d\d-\d\d\d\d'
resultado = re.search(patron2, texto2)
print(resultado)
print(resultado.group())

# patron2 = r'\d{3}-\d{3}-\d{4}'
patron2 = re.compile(r'(\d{3})-(\d{3})-(\d{4})')
resultado = re.search(patron2, texto2)
print(resultado)
print(resultado.group())
print(resultado.group(2))

# contrasenia = input("Contraseña: ")
# valPwd = r'\D{1}\w{7}'
# check = re.search(valPwd, contrasenia)
# print(check)

texto3 = 'No atendemos los lunes por la tarde'
busc = re.search(r'lunes|martes', texto3)
print(busc)
busc = re.search(r'demos', texto3)
print(busc)
busc = re.search(r'....demos...', texto3)
print(busc)
# Negación de una búsqueda al inicio
busc = re.search(r'^\D', texto3)
print(busc)
# Negación de una búsuqeda al final
busc = re.search(r'\D$', texto3)
print(busc)
# Excluye lo que se coloque en el pattern
busc = re.findall(r'[^\s]', texto3)
print(busc)
# Excluye lo que se coloque en el pattern pero agrupa por palabras
busc = re.findall(r'[^\s]+', texto3)
print(busc)

email = 'ivanudg@hotmail.'
patron = r'\w+\@{1}\w+\.com'
busc = re.search(patron, email)
print(busc)
if busc:
    print('OK')
else:
    print('Error')


def verificar_saludo(frase):
    patron = r'Hola'
    verifica = re.search(patron, frase)
    if verifica:
        print("Ok")
    else:
        print("No has saludado")

verificar_saludo('Hola, que tal')


def verificar_cp(cp):
    patron = r'\w{2}\d{4}'
    verifica = re.search(patron, cp)
    if verifica:
        print("Ok")
    else:
        print("El código postal ingresado no es correcto")


verificar_cp('XX124')

