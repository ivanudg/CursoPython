def contar_primos( num ):
    primos = [2]
    for n in range(3, num):
        if num%n == 0:
            print(f'El número { n } es primo')
            primos.append( n )

    return len( primos )

print( contar_primos( 50 ) )