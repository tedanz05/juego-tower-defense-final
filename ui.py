# utils.py
import pygame

def mostrar_texto(texto, x, y, pantalla, fuente, color=(255,255,255)):
    t = fuente.render(texto, True, color)
    pantalla.blit(t, (x, y))

def posicion_click(mouse_pos, TILE_SIZE):
    x, y = mouse_pos
    return (x // TILE_SIZE) * TILE_SIZE + TILE_SIZE // 2, (y // TILE_SIZE) * TILE_SIZE + TILE_SIZE // 2
