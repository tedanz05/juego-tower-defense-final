import pygame
import os
import math
from settings import TILE_SIZE, VERDE, NEGRO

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

        # ✅ Ruta segura
        ruta_sprite = os.path.join("assets", "images", "enemigos", "enemigo1.png")
        self.recompensado = False  # Para no repetir el premio


        try:
            self.sprite = pygame.image.load(ruta_sprite).convert_alpha()
            self.sprite = pygame.transform.scale(self.sprite, (TILE_SIZE // 2, TILE_SIZE // 2))
        except Exception as e:
            print(f"Error cargando sprite del enemigo: {e}")
            self.sprite = pygame.Surface((TILE_SIZE // 2, TILE_SIZE // 2))
            self.sprite.fill((255, 0, 0))  # Color rojo visible
