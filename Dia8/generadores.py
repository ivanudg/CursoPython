def mi_funcion():
    list = []
    for x in range(1, 5):
        list.append(x * 10)
    return list


def mi_generador():
    for x in range(1, 5):
        yield x * 10


def mi_generador2():
    x = 1
    yield x
    x += 1
    yield x
    x += 1
    yield x


def multiplos():
    x = 1
    while True:
        yield 7*x
        x += 1


print(mi_funcion())
print(mi_generador())

g = mi_generador()

print(next(g))
print(next(g))
print(next(g))
print(next(g))

print('*' * 20)

g2 = mi_generador2()
print(next(g2))
print('Hola')
print(next(g2))
print(next(g2))

print('*'*50)

multi = multiplos()
print(next(multi))
print(next(multi))
print(next(multi))
print(next(multi))
