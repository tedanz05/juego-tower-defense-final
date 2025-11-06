import pygame
import math

class Enemigo2:
    def __init__(self, camino, vida, velocidad, recompensa=20):
        self.camino = camino
        self.pos = list(camino[0])
        self.indice_camino = 0
        self.vida = vida  # vida actual
        self.vida_max = vida  # vida máxima para la barra
        self.velocidad = velocidad  # más rápido
        self.recompensa = recompensa
        self.vivo = True

    def mover(self):
        if self.indice_camino < len(self.camino)-1:
            destino = self.camino[self.indice_camino+1]
            dx = destino[0] - self.pos[0]
            dy = destino[1] - self.pos[1]
            distancia = math.hypot(dx, dy)
            if distancia == 0:
                self.indice_camino += 1
            else:
                dx /= distancia
                dy /= distancia
                self.pos[0] += dx * self.velocidad
                self.pos[1] += dy * self.velocidad
                if math.hypot(destino[0]-self.pos[0], destino[1]-self.pos[1]) < self.velocidad:
                    self.pos = list(destino)
                    self.indice_camino += 1
        else:
            return "llego"

    def dibujar(self, pantalla, imagen):
        if self.vivo:
            rect = imagen.get_rect(center=self.pos)
            pantalla.blit(imagen, rect)
