import pygame
import math
from clases.proyectil import Proyectil

class TorreBase:
    def __init__(self, x, y, base_img, canon_img, rango, daño, tiempo_entre_disparos):
        self.pos = (x, y)
        self.base_img = base_img
        self.canon_img = canon_img
        self.rango = rango
        self.daño = daño
        self.tiempo_entre_disparos = tiempo_entre_disparos  # en milisegundos
        self.ultimo_disparo = pygame.time.get_ticks()
        self.precio_mejora = 100
        self.nivel = 1

    def mejorar(self):
        self.nivel += 1
        self.daño += 5  # aumenta daño
        self.rango += 20  # aumenta rango
        self.precio_mejora += 50  # aumenta el costo de la siguiente mejora

    def vender(self):
        return 50 * self.nivel  # dinero recuperado al vender

# ===================== TORRE DE ÁREA =====================
class TorreArea(TorreBase):
    def __init__(self, x, y, base_img, canon_img, sonido_disparo=None):
        super().__init__(x, y, base_img, canon_img,
                         rango=160, daño=15, tiempo_entre_disparos=1500)  # 1.5 segundos
        self.sonido_disparo = sonido_disparo

    def actualizar(self, enemigos, proyectiles):
        ahora = pygame.time.get_ticks()
        if ahora - self.ultimo_disparo >= self.tiempo_entre_disparos:
            # Buscar enemigos en rango
            enemigos_en_rango = [e for e in enemigos if e.vivo and math.hypot(e.pos[0]-self.pos[0], e.pos[1]-self.pos[1]) <= self.rango]
            # Disparar hasta 2 enemigos
            for e in enemigos_en_rango[:2]:
                proyectiles.append(Proyectil(self.pos, e, self.daño))
                if self.sonido_disparo:
                    self.sonido_disparo.play()
            if enemigos_en_rango:
                self.ultimo_disparo = ahora

# ===================== TORRE DE DISPARO ÚNICO =====================
class TorreUnico(TorreBase):
    def __init__(self, x, y, base_img, canon_img, sonido_disparo=None):
        super().__init__(x, y, base_img, canon_img,
                         rango=200, daño=10, tiempo_entre_disparos=600)  # 0.6 segundos
        self.sonido_disparo = sonido_disparo

    def actualizar(self, enemigos, proyectiles):
        ahora = pygame.time.get_ticks()
        if ahora - self.ultimo_disparo >= self.tiempo_entre_disparos:
            enemigos_en_rango = [e for e in enemigos if e.vivo and math.hypot(e.pos[0]-self.pos[0], e.pos[1]-self.pos[1]) <= self.rango]
            if enemigos_en_rango:
                # Elegir el enemigo más cercano
                enemigo_cercano = min(enemigos_en_rango, key=lambda e: math.hypot(e.pos[0]-self.pos[0], e.pos[1]-self.pos[1]))
                proyectiles.append(Proyectil(self.pos, enemigo_cercano, self.daño))
                if self.sonido_disparo:
                    self.sonido_disparo.play()
                self.ultimo_disparo = ahora
