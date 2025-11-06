# clases/powerup.py
import pygame
import random
import time
import math

class CajaPowerUp:
    def __init__(self, efecto, pantalla, ANCHO, ALTO):
        self.pos = (random.randint(50, ANCHO-50), random.randint(50, ALTO-50))
        self.radio = 20
        self.efecto = efecto
        self.tiempo_aparicion = time.time()
        self.duracion = 3
        self.pantalla = pantalla
        if efecto == 'x2_dinero':
            self.color = (255, 215, 0)
        elif efecto == 'x2_daño':
            self.color = (255, 0, 0)
        else:
            self.color = (0, 255, 0)

    def dibujar(self):
        pygame.draw.rect(self.pantalla, self.color,
                         (self.pos[0]-self.radio, self.pos[1]-self.radio,
                          self.radio*2, self.radio*2))

    def esta_activa(self):
        return (time.time() - self.tiempo_aparicion) < self.duracion

    def recolectar(self, torres, dinero):
        for torre in torres:
            dx = torre.pos[0] - self.pos[0]
            dy = torre.pos[1] - self.pos[1]
            if math.hypot(dx, dy) < 50:
                if self.efecto == 'x2_dinero':
                    dinero *= 2
                elif self.efecto == 'x2_daño':
                    for t in torres:
                        t.daño *= 2
                return True, dinero
        return False, dinero
