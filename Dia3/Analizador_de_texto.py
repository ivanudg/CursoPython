texto = input( "Ingresa un texto:" )
texto = texto.lower()

print("------------------------------------------------------------------------------------------")

letras = []
letras.append( input( "Ingresa la primera letra: " ).lower() )
letras.append( input( "Ingresa la segunda letra: " ).lower() )
letras.append( input( "Ingresa la tercera letra: " ).lower() )

palabras = texto.split()
tot_palabras = len( palabras )

letra_inicial = texto[0].upper()
letra_final = texto[-1]

palabras.reverse()
texto_invertido = ' '.join( palabras )

buscar_python = 'python' in texto
resp_buscar = { True: "Si", False: "No" }

print("------------------------------------------------------------------------------------------")
print("CANTIDAD DE LETRAS")
print(f"La letra '{ letras[0] }' se repite { texto.count( letras[0] ) } veces(s) en el texto" )
print(f"La letra '{ letras[1] }' se repite { texto.count( letras[1] ) } veces(s) en el texto")
print(f"La letra '{ letras[2] }' se repite { texto.count( letras[2] ) } veces(s) en el texto")
print("------------------------------------------------------------------------------------------")
print("CANTIDAD DE PALABRAS")
print(f"El texto contiene un total de { tot_palabras } palabra(s)")
print("------------------------------------------------------------------------------------------")
print("LETRAS DE INICIO Y DE FIN")
print(f"La primer letra del texto es { letra_inicial }")
print(f"La útima letra del texto es { letra_final }")
print("------------------------------------------------------------------------------------------")
print("TEXTO INVERTIDO")
print(f"Si ordenamos tu texto al revez va a decir: '{ texto_invertido }'" )
print("------------------------------------------------------------------------------------------")
print("BUSCANDO LA PALABRA PYTHON")
print(f"La palabra Python se encuentra en el texto? { resp_buscar[buscar_python] }")
print("------------------------------------------------------------------------------------------")