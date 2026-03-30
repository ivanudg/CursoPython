def devolver_distintos( num1, num2, num3 ):
    total = 0
    resultado = 0
    lista = [ num1, num2, num3 ]
    lista.sort()
    for num in lista:
        total += num

    if total < 10:
        resultado = min( lista )
    elif total > 15:
        resultado = max( lista )
    else:
        resultado = lista[1]
    
    return resultado

res = devolver_distintos( 1,6,5 )
print( res )