from pathlib import Path

base = Path.home()
guia = Path(base, 'Europa', 'España', Path('Barcelona', 'Sagrada_Familia.txt'))
guia2 = guia.with_name("La_Pedrera.txt")
guia3 = Path( "C:/Users/jiuribe/Downloads/test", "Europa" )

print( base )
print( guia )
print( guia.parent.parent )
print( guia2 )
# for f in Path(guia3).glob("*.txt"):
for f in Path(guia3).glob("**/*.txt"):
    print(f)

base2 = Path('C:/Users/jiuribe/Downloads/test')
guia4 = Path('Europa', 'España', 'Barcelona', 'Sagrada_Familia.txt')

print(guia4)
en_europa = guia4.relative_to(Path("Europa"))
en_espana = guia4.relative_to(Path("Europa", "España"))
print(en_europa)
print(en_espana)
