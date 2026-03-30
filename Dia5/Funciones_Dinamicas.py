def chequear_3_cifras( numero ):
    return numero in range( 100, 1000 )

suma = 586 + 402

resultado = chequear_3_cifras( suma )
print( resultado )

#----------------------------------------------------------

def chequear_3_cifras2( lista ):
    lista3num = []
    for n in lista:
        if n in range( 100, 1000 ):
            lista3num.append( n )
        else:
            pass
    return lista3num
    
resultado2 = chequear_3_cifras2( [555, 99, 600] )
print( resultado2 )