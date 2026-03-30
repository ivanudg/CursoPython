import bs4
import requests

#Crear URL sin número de página
url_base = 'https://books.toscrape.com/catalogue/page-{}.html'

#Lista de títulos con 4 o 5 estrellas
libros_raiting = []

# Inicializar scraping
html = requests.get(url_base.format(1), verify=False)
sopa = bs4.BeautifulSoup(html.content, 'lxml')

# Obtener total de páginas
def tot_pages( htmlClass ):
    #current = sopa.select('.current')
    current = sopa.select( htmlClass )
    txt_current = current[0].getText().split()
    pages = txt_current[len(txt_current) - 1]
    return int(pages)



# Iterar páginas
tot_P = tot_pages( '.current' ) + 1
for page in range( 1, tot_P ):
    # Crear sopa por cada página
    url_page = url_base.format(page)
    res = requests.get(url_page, verify=False)
    soup = bs4.BeautifulSoup(res.text, 'lxml')

    # Seleccionar datos de los libros
    libros = sopa.select('.product_pod')

    #Iterar en los libros
    for libro in libros:
        # Revisar  que tengan 4 o 5 estrellas
        if len(libro.select('.star-rating.Four')) != 0 or len(libro.select('.star-rating.Five')) != 0:
            titulo = libro.select('a')[1]['title']

            # Agregar el libro a la lista
            libros_raiting.append( titulo )


# Ver libros en consola
for t in libros_raiting:
    print( t )

print(len(libros_raiting))