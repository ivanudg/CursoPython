monedas = 5

while monedas > 0:
    print(f"Tengo {monedas} monedas")
    monedas -= 1
else:
    print("No tengo mas dinero")

#-------------------------------------------------------
respuesta = "s"

while respuesta == "s":
    respuesta = input("Quieres seguir? (s/n):")
else:
    print("Gracias")
#-------------------------------------------------------
#resp = "s"

#while resp == "s":
#    pass #Sirve para decirle al codigo que avanze sin hacer nada

#print("Hola")

#-------------------------------------------------------
nombre = input("Tu nombre:")

for letra in nombre:
    if letra == 'r':
        #break
        continue
    print(letra)