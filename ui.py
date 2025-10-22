import pygame
from settings import BLANCO

class UI:
    def __init__(self):
        self.font = pygame.font.Font(None, 36)

    def dibujar(self, pantalla, dinero, vidas, oleada):
        texto = self.font.render(f"Dinero: {dinero}  Vidas: {vidas}  Oleada: {oleada}", True, BLANCO)
        pantalla.blit(texto, (10, 10))
