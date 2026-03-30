import pygame
import random
import math
from pygame import mixer

# Inicializar Pygame
pygame.init()

# Genera la pantalla a mostrar
pantalla = pygame.display.set_mode((800, 600))
fondo = pygame.image.load("recursos\Fondo.jpg")

# Título e ícono
pygame.display.set_caption("Invasión Espacial")
icono = pygame.image.load("recursos\\ovni.png")
pygame.display.set_icon(icono)

# Agregar música
mixer.music.load('recursos\MusicaFondo.mp3')
mixer.music.set_volume(0.3)
mixer.music.play(-1)

# Variables Jugador
img_jugador = pygame.image.load("recursos\\cohete.png")
jugador_x = 368
jugador_y = 500
jugador_x_cambio = 0

# Variables enemigo
img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 8

for e in range(cantidad_enemigos):
    img_enemigo.append(pygame.image.load("recursos\\enemigo.png"))
    enemigo_x.append(random.randint(0, 736))
    enemigo_y.append(random.randint(0, 200))
    enemigo_x_cambio.append(0.3)
    enemigo_y_cambio.append(50)

# Variables bala
balas = []
img_bala = pygame.image.load("recursos\\bala.png")
bala_x = 0
bala_y = 500
bala_y_cambio = 2
bala_visible = False

# Varibales para puntaje
puntaje = 0
fuente = pygame.font.Font('recursos\\game_over.ttf', 80)
texto_x = 10
texto_y = 10

# Función mostrar puntaje
def mostrar_puntaje(x, y):
    texto = fuente.render(f'Puntaje: {puntaje}', True, (255, 255, 255))
    pantalla.blit(texto, (x, y))

# Función Jugador
def jugador(x, y):
    pantalla.blit(img_jugador, (x, y))

# Función Enemigo
def enemigo(x, y, ene):
    pantalla.blit(img_enemigo[ene], (x, y))

#Función disparar bala
def disparar_bala(x, y):
    global bala_visible
    bala_visible = True
    pantalla.blit(img_bala, (x + 16, y + 10))

# Detecta colisión entre la bala y el enemigo
def detectar_colision(x_1, y_1, x_2, y_2):
    distancia = math.sqrt(math.pow(x_1 - x_2, 2) + math.pow(y_1 - y_2, 2))
    if distancia < 27:
        return True
    else:
        return False

# Fin del juego
fuente_final = pygame.font.Font('recursos\\game_over.ttf', 150)

def texto_final():
    miFuenteFinal = fuente_final.render('JUEGO TERMINADO', True, (255, 255, 255))
    pantalla.blit(miFuenteFinal, (150, 200))

# Loop del juego
se_ejecuta = True
while se_ejecuta:

    # RGB de fondeo de pantalla
    #pantalla.fill((205, 144, 228))
    pantalla.blit(fondo, (0, 0))

    # Iteración de eventos
    for event in pygame.event.get():
        # Evento para cerrar programa
        if event.type == pygame.QUIT:
            se_ejecuta = False

        #Evento que valida si se presionó alguna flecha
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                jugador_x_cambio -= 0.5
            if event.key == pygame.K_RIGHT:
                jugador_x_cambio += 0.5
            # Evento disparar bala
            if event.key == pygame.K_SPACE:
                sonido_bala = mixer.Sound('recursos\\disparo.mp3')
                sonido_bala.play()
                nueva_bala = {
                    "x": jugador_x,
                    "y": jugador_y,
                    "velocidad": -5
                }
                # bala_x = jugador_x
                balas.append(nueva_bala)
                if not bala_visible:
                    disparar_bala(bala_x, bala_y)

        # Evento que valida si se soltó alguna flecha
        if event.type == pygame.KEYUP:
            if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                jugador_x_cambio = 0

    # Eventos para modificar ubicación
    jugador_x += jugador_x_cambio

    #Mantener dentro de bordes de pantalla al jugador
    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    # Eventos para modificar ubicación
    for e in range(cantidad_enemigos):

        # Fin del juego
        if enemigo_y[e] >= 500:
            for k in range(cantidad_enemigos):
                enemigo_y[k] = 1000
            texto_final()
            break

        enemigo_x[e] += enemigo_x_cambio[e]

        # Mantener dentro de bordes de pantalla al enemigo
        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] += 0.3
            enemigo_y[e] += enemigo_y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] -= 0.3
            enemigo_y[e] += enemigo_y_cambio[e]

        # Colisión
        for bala in balas:
            colision_bala_enemigo = detectar_colision(enemigo_x[e], enemigo_y[e], bala["x"], bala["y"])
            if colision_bala_enemigo:
                sonido_colision = mixer.Sound("recursos\\Golpe.mp3")
                sonido_colision.play()
                balas.remove(bala)
                puntaje += 1
                enemigo_x[e] = random.randint(0, 736)
                enemigo_y[e] = random.randint(20, 200)
                break


        # Carga a jugador en enemigo
        enemigo(enemigo_x[e], enemigo_y[e], e)

    # Movimiento de bala
    for bala in balas:
        bala["y"] += bala["velocidad"]
        pantalla.blit(img_bala, (bala["x"] + 16, bala["y"] + 10))
        if bala["y"] < 0:
            balas.remove(bala)

    if bala_visible:
        disparar_bala(bala_x, bala_y)
        bala_y -= bala_y_cambio

    # Carga a jugador en pantalla
    jugador(jugador_x, jugador_y)

    # Mostrar puntaje
    mostrar_puntaje(texto_x, texto_y)

    # Actualizar pantalla
    pygame.display.update()