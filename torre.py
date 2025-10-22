import pygame
from proyectil import Proyectil
from settings import TILE_SIZE, VERDE

class Torre:
    def __init__(self, x, y):
        self.pos = (x, y)
        self.rango = 210
        self.tiempo_entre_disparos = 30  # frames
        self.temporizador = 0
        self.daño = 32

    def actualizar(self, enemigos, proyectiles):
        self.temporizador += 1
        for enemigo in enemigos:
            if enemigo.vivo:
                dx = enemigo.pos[0] - self.pos[0]
                dy = enemigo.pos[1] - self.pos[1]
                distancia = (dx**2 + dy**2)**0.5
                if distancia <= self.rango and self.temporizador >= self.tiempo_entre_disparos:
                    proyectiles.append(Proyectil(self.pos, enemigo))
                    self.temporizador = 0
                    break

    def dibujar(self, pantalla):
        pygame.draw.circle(pantalla, VERDE, self.pos, TILE_SIZE//2)
