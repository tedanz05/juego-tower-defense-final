import pygame
from settings import NEGRO

class Proyectil:
    def __init__(self, pos, objetivo):
        self.pos = list(pos)
        self.objetivo = objetivo
        self.velocidad = 6
        self.daño = 25
        self.activo = True
        self.recompensa_obtenida = 0  # ← Nueva línea

    def mover(self):
        if not self.objetivo.vivo:
            self.activo = False
            return
        dx = self.objetivo.pos[0] - self.pos[0]
        dy = self.objetivo.pos[1] - self.pos[1]
        distancia = (dx**2 + dy**2)**0.5
        if distancia < 10:
            self.objetivo.vida -= self.daño
            if self.objetivo.vida <= 0:
                self.objetivo.vivo = False
                self.recompensa_obtenida = self.objetivo.recompensa  # ← Guardamos recompensa
            self.activo = False
        else:
            self.pos[0] += self.velocidad * dx / distancia
            self.pos[1] += self.velocidad * dy / distancia

    def dibujar(self, pantalla):
        pygame.draw.circle(pantalla, NEGRO, (int(self.pos[0]), int(self.pos[1])), 5)
