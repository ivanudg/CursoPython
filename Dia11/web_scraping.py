import bs4
import requests

url = 'https://www.apple.com/mx/'

resultado = requests.get(url, verify=False)
#print(resultado.text)

sopa = bs4.BeautifulSoup(resultado.text, 'lxml')
#sopa = bs4.BeautifulSoup(resultado.text, 'html.parser')

columna_lateral = sopa.select('.globalnav li a .globalnav-link-text')
#columna_lateral = sopa.select('.globalnav li a')
for a in columna_lateral:
    print( a.getText() )