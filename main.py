import pygame
import math
import random
import os

# ==== CONFIGURACIÓN ====
ANCHO = 1400
ALTO = 1000
FPS = 60
TILE_SIZE = 64

pygame.init()
pygame.mixer.init()
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Tower Defense - Tienda y Mejoras")
clock = pygame.time.Clock()
fuente = pygame.font.Font(None, 36)

# Sonidos
sonido_disparo = pygame.mixer.Sound("assets/sounds/disparo.wav")
sonido_torre = pygame.mixer.Sound("assets/sounds/mejora.wav")

# ==== CARGA DE IMÁGENES ====
fondo_mapa = pygame.image.load("assets/images/fondo_mapa.png").convert()
fondo_mapa = pygame.transform.scale(fondo_mapa, (ANCHO, ALTO))

torre_img = pygame.image.load("assets/images/torre.png").convert_alpha()
torre_img = pygame.transform.scale(torre_img, (TILE_SIZE, TILE_SIZE))

enemigo_img = pygame.image.load("assets/images/enemigo.png").convert_alpha()
enemigo_img = pygame.transform.scale(enemigo_img, (TILE_SIZE//2, TILE_SIZE//2))

# ==== COLORES ====
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
VERDE = (0, 255, 0)
ROJO = (255, 0, 0)
GRIS = (120, 120, 120)
VERDE_OSCURO = (0, 180, 0)
AMARILLO = (255, 255, 0)

# ==== CAMINO ====  
camino = [
    (10, 530), (220, 530), (220, 250), (500, 250),
    (500, 630), (840, 630), (840, 450), (1100, 450),
    (1200, 450), (1300, 450)
]

slots_torres = [
    (130, 300), (1000, 360), (600, 740),
    (380, 400), (600, 270), (768, 500), (1350, 560),
    (1000, 630)
]

# ==== CLASES ====
class Enemigo:
    def __init__(self, camino, vida_base, velocidad):
        self.camino = camino
        self.indice = 0
        self.pos = list(camino[0])
        self.vida = vida_base
        self.vida_max = vida_base
        self.velocidad = velocidad
        self.vivo = True
        self.recompensa = 20

    def mover(self):
        if self.indice < len(self.camino) - 1:
            objetivo = self.camino[self.indice + 1]
            dx = objetivo[0] - self.pos[0]
            dy = objetivo[1] - self.pos[1]
            distancia = math.hypot(dx, dy)
            if distancia < self.velocidad:
                self.indice += 1
            else:
                self.pos[0] += self.velocidad * dx / distancia
                self.pos[1] += self.velocidad * dy / distancia
        else:
            self.vivo = False
            return "llego"

    def dibujar(self, pantalla):
        x, y = int(self.pos[0]), int(self.pos[1])
        pantalla.blit(enemigo_img, (x, y))
        porcentaje = self.vida / self.vida_max
        pygame.draw.rect(pantalla, NEGRO, (x, y - 8, TILE_SIZE//2, 5))
        pygame.draw.rect(pantalla, VERDE, (x, y - 8, int(TILE_SIZE//2 * porcentaje), 5))

class Torre:
    def __init__(self, x, y):
        self.pos = (x, y)
        self.nivel = 1
        self.rango = 165
        self.daño = 25
        self.tiempo_entre_disparos = 60
        self.temporizador = 0
        self.precio_mejora = 75

    def actualizar(self, enemigos, proyectiles):
        self.temporizador += 1
        for enemigo in enemigos:
            if enemigo.vivo:
                dx = enemigo.pos[0] - self.pos[0]
                dy = enemigo.pos[1] - self.pos[1]
                distancia = math.hypot(dx, dy)
                if distancia <= self.rango and self.temporizador >= self.tiempo_entre_disparos:
                    proyectiles.append(Proyectil(self.pos, enemigo, self.daño))
                    sonido_disparo.play()  # Sonido disparo
                    self.temporizador = 0
                    break

    def mejorar(self):
        self.nivel += 1
        self.daño += 15
        self.rango += 15
        self.tiempo_entre_disparos = max(20, self.tiempo_entre_disparos - 5)
        self.precio_mejora += 70

    def dibujar(self, pantalla):
        x = self.pos[0] - torre_img.get_width() // 2
        y = self.pos[1] - torre_img.get_height() // 2
        pantalla.blit(torre_img, (x, y))
        texto = fuente.render(f"{self.nivel}", True, AMARILLO)
        pantalla.blit(texto, (self.pos[0] - 10, self.pos[1] - 45))

class Proyectil:
    def __init__(self, pos, objetivo, daño):
        self.pos = list(pos)
        self.objetivo = objetivo
        self.velocidad = 8
        self.daño = daño
        self.activo = True
        self.daño_hecho = False

    def mover(self):
        if not self.objetivo.vivo:
            self.activo = False
            return
        dx = self.objetivo.pos[0] - self.pos[0]
        dy = self.objetivo.pos[1] - self.pos[1]
        distancia = math.hypot(dx, dy)
        if distancia < 10:
            if not self.daño_hecho:
                self.objetivo.vida -= self.daño
                if self.objetivo.vida <= 0:
                    self.objetivo.vivo = False
                self.daño_hecho = True
            self.activo = False
        else:
            self.pos[0] += self.velocidad * dx / distancia
            self.pos[1] += self.velocidad * dy / distancia

    def dibujar(self, pantalla):
        pygame.draw.circle(pantalla, AMARILLO, (int(self.pos[0]), int(self.pos[1])), 5)

# ==== FUNCIONES ====
def mostrar_texto(texto, x, y, color=BLANCO):
    t = fuente.render(texto, True, color)
    pantalla.blit(t, (x, y))

def posicion_click(mouse_pos):
    x, y = mouse_pos
    return (x // TILE_SIZE) * TILE_SIZE + TILE_SIZE // 2, (y // TILE_SIZE) * TILE_SIZE + TILE_SIZE // 2

# ==== VARIABLES ====
enemigos = []
proyectiles = []
torres = []

dinero = 150
vidas = 10
oleada = 0
enemigos_restantes = 0
contador_spawn = 0
enemigos_por_oleada = 5
dificultad = 1.5

# ==== LOOP PRINCIPAL ====
ejecutando = True
while ejecutando:
    clock.tick(FPS)
    pantalla.blit(fondo_mapa, (0, 0))

    # Oleadas
    if enemigos_restantes == 0 and len(enemigos) == 0:
        oleada += 1
        enemigos_restantes = enemigos_por_oleada + oleada * 2
        print(f"== Oleada {oleada} ==")

    if enemigos_restantes > 0:
        contador_spawn += 1
        if contador_spawn > 60:
            vida = int(10 + (oleada * 25) * dificultad)
            velocidad = 0.7 + 0.4 * (oleada - 1)
            enemigos.append(Enemigo(camino, vida, velocidad))
            enemigos_restantes -= 1
            contador_spawn = 0

    # Eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
        if evento.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            for s in slots_torres:
                if math.hypot(pos[0] - s[0], pos[1] - s[1]) < TILE_SIZE:
                    if evento.button == 1:
                        if all(t.pos != s for t in torres) and dinero >= 100:
                            torres.append(Torre(*s))
                            dinero -= 100
                            sonido_torre.play()  # Sonido colocar torre
                    elif evento.button == 3:
                        for t in torres:
                            if t.pos == s and dinero >= t.precio_mejora:
                                dinero -= t.precio_mejora
                                t.mejorar()

    # Actualizar enemigos
    for enemigo in enemigos:
        resultado = enemigo.mover()
        if resultado == "llego":
            vidas -= 1
    enemigos = [e for e in enemigos if e.vivo]

    # Actualizar torres
    for torre in torres:
        torre.actualizar(enemigos, proyectiles)

    # Actualizar proyectiles
    for p in proyectiles[:]:
        p.mover()
        if not p.activo:
            if p.daño_hecho and not p.objetivo.vivo:
                dinero += p.objetivo.recompensa
            proyectiles.remove(p)

    # Dibujar todo
    for s in slots_torres:
        if all(t.pos != s for t in torres):  # Solo dibujar si NO hay torre en esa posición
            pygame.draw.circle(pantalla, (100, 200, 100), s, 20, 2)

    for torre in torres:
        torre.dibujar(pantalla)
    for enemigo in enemigos:
        enemigo.dibujar(pantalla)
    for p in proyectiles:
        p.dibujar(pantalla)

    mostrar_texto(f"Dinero: {dinero}", 10, 10)
    mostrar_texto(f"Vidas: {vidas}", 10, 40)
    mostrar_texto(f"Oleada: {oleada}", 10, 70)
    mostrar_texto("Click izq: colocar / Click der: mejorar", 10, 100, AMARILLO)

    pygame.display.flip()

    if vidas <= 0:
        ejecutando = False

pygame.quit()
print("Juego terminado")
