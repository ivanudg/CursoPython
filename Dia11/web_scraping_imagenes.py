import requests
from selenium import webdriver
import bs4
import time

url = 'https://www.udemy.com/user/fedegaray/'
driver = webdriver.Chrome()
driver.get(url)
time.sleep(5)

sopa = bs4.BeautifulSoup(driver.page_source, 'html.parser')
imagenes = sopa.select('.card-media-image-module--image---SB4-')

for i, imagen in enumerate(imagenes):
    #print(imagen.get('src'))
    src_img = imagen['src']
    req_img = requests.get(src_img, verify=False)
    #print( req_img )
    f = open(f'imagen_{i}.png', 'wb')
    f.write(req_img.content)
    f.close()

driver.quit()