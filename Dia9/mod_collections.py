from collections import Counter, defaultdict, namedtuple, deque

"""
Ejercicios de Counter
"""
print('*'*25)
print('Ejercicios de Counter')
numeros = [8, 5, 6, 4, 6, 8, 9, 6, 3, 4, 5, 6]
print(Counter(numeros))

palabra = 'Mississipie'
print(Counter(palabra))

frase = 'al pan pan y al vino vino'
print(Counter(frase.split()))

serie = Counter([1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 4])
print(serie)
print(serie.most_common())
print(serie.most_common(1))
print(serie.most_common(2))

# Regresa los elementos únicos sin repetir
print(list(serie))

"""
Ejercicios de defaultdict
"""
print('*'*25)
print('Ejercicios de defaultdict')
# mi_dic = {'uno': 'verde', 'dos': 'azul', 'tres': 'rojo'}
# Si no existe una key en el diccionario regresa por default 'nada'
mi_dic = defaultdict(lambda: 'nada')
mi_dic['uno'] = 'verde'
print(mi_dic['dos'])
print(mi_dic)

"""
Ejercicios de namedtuple
"""
print('*'*25)
print('Ejercicios de namedtuple')
mi_tupla = (500, 18, 65)
print(mi_tupla[1])
Persona = namedtuple('Persona', ['nombre', 'altura', 'peso'])
ariel = Persona('Ariel', '1.76', '79')
print(ariel.nombre)
print(ariel[0])
print(ariel.altura)

"""
Ejercicios de deque
"""
print('*'*25)
print('Ejercicios de deque')
# Crear una deque
d = deque([1, 2, 3])
# Agregar elementos al inicio
d.appendleft(0)
print(d)

# Agregar elementos al final
d.append(4)
print(d)

# Eliminar elementos del inicio
d.popleft()
print(d)

# Eliminar elementos del final
d.pop()
print(d)
