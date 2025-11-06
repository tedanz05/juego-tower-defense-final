import pygame
import math

class Proyectil:
    def __init__(self, pos, objetivo, daño):
        self.pos = list(pos)
        self.objetivo = objetivo
        self.velocidad = 8
        self.daño = daño
        self.activo = True

    def mover(self):
        if not self.activo or not self.objetivo.vivo:
            self.activo = False
            return

        dx = self.objetivo.pos[0] - self.pos[0]
        dy = self.objetivo.pos[1] - self.pos[1]
        distancia = math.hypot(dx, dy)

        if distancia < 5:
            self.objetivo.vida -= self.daño
            if self.objetivo.vida <= 0:
                self.objetivo.vivo = False
            self.activo = False
        else:
            self.pos[0] += self.velocidad * dx / distancia
            self.pos[1] += self.velocidad * dy / distancia

    def dibujar(self, pantalla):
        if self.activo:
            pygame.draw.circle(pantalla, (255, 255, 0), (int(self.pos[0]), int(self.pos[1])), 5)
