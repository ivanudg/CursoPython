lista = [ 'a', 'b', 'c', 'd' ]

for letra in lista:
    num_letra = lista.index(letra) + 1
    print(f"Letra {num_letra}: {letra}")

lista2 = ['Pablo', "Laura", "Fede", "Luis", "Julio"]

for nombre in lista2:
    if nombre.startswith('L'):
        print(nombre)
        
numeros = [ 1, 2, 3, 4, 5 ]
mi_valor = 0

for numero in numeros:
    mi_valor = mi_valor + numero

print( mi_valor )

palabra = "Python es genial"

for letra in palabra:
    print(letra)
    
for letra2 in "Python":
    print(letra2)

for a,b in [ [1,2], [3,4], [5,6] ]:
    print(a)
    print(b)
    
dic = { "clave1": 'a', "clave2": 'b', "clave3": 'c' }
for item in dic.items():
    print(item)

for item in dic.values():
    print(item)

for a,b in dic.items():
    print(a,b)