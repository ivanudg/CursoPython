def texto( palabra ):
    lista = list( set( palabra ) )
    lista.sort()
    print( lista )

texto( 'entretenido' )