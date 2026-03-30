def repetidos( *args ):
    last = ''
    for num in args:
        resultado = False
        if num == last and num == 0:
            resultado = True
            break
        else:
            resultado = False
        last = num
    return resultado

print( repetidos( 5,6,1,0,0,9,3,5 ) )
print( repetidos( 6,0,5,1,0,3,0,1 ) )