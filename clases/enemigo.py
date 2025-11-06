import pygame
import math

class Enemigo:
    def __init__(self, camino, vida, velocidad, recompensa=20):
        self.camino = camino
        self.pos = list(camino[0])
        self.indice_objetivo = 1
        self.vida_max = vida
        self.vida = vida
        self.velocidad = velocidad
        self.vivo = True
        self.recompensa = recompensa
        self.angulo = 0  # Para rotación del sprite

    def mover(self):
        if not self.vivo:
            return

        if self.indice_objetivo < len(self.camino):
            objetivo = self.camino[self.indice_objetivo]
            dx = objetivo[0] - self.pos[0]
            dy = objetivo[1] - self.pos[1]
            distancia = math.hypot(dx, dy)

            if distancia < self.velocidad:
                self.pos = list(objetivo)
                self.indice_objetivo += 1
            else:
                self.pos[0] += self.velocidad * dx / distancia
                self.pos[1] += self.velocidad * dy / distancia

            # Actualizar ángulo para rotación en curvas
            self.angulo = math.degrees(math.atan2(dy, dx))
        else:
            self.vivo = False
            return "llego"

    def dibujar(self, pantalla, imagen):
        if self.vivo:
            # Rotar la imagen hacia la dirección de movimiento
            imagen_rotada = pygame.transform.rotate(imagen, -self.angulo)
            rect = imagen_rotada.get_rect(center=(int(self.pos[0]), int(self.pos[1])))
            pantalla.blit(imagen_rotada, rect)

            # Barra de vida encima
            barra_ancho = 40
            barra_alto = 5
            vida_ratio = self.vida / self.vida_max
            pygame.draw.rect(pantalla, (255, 0, 0), (self.pos[0] - barra_ancho/2, self.pos[1] - 35, barra_ancho, barra_alto))
            pygame.draw.rect(pantalla, (0, 255, 0), (self.pos[0] - barra_ancho/2, self.pos[1] - 35, barra_ancho * vida_ratio, barra_alto))
