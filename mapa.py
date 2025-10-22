from settings import TILE_SIZE

# ==== MAPA ====
# 0 = terreno vacío
# 1 = camino

mapa = [
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
    [0,0,0,1,0,0,0,0,0,0,1,1,1,0,0,0,0,0,0,0,0,0],
    [0,0,0,1,0,0,0,0,0,0,1,0,1,0,0,0,0,0,0,0,0,0],
    [0,0,0,1,1,1,1,1,1,1,1,0,1,1,1,1,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,1,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,1,1,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0],
    [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1],
]

# ==== GENERAR CAMINO AUTOMÁTICO ====
camino = [(col * TILE_SIZE, fila * TILE_SIZE)
          for fila, fila_datos in enumerate(mapa)
          for col, valor in enumerate(fila_datos) if valor == 1]

# ==== SLOTS DE TORRES CERCA DEL CAMINO ====
slots_torres = [
    (TILE_SIZE*3 + TILE_SIZE//2, TILE_SIZE + TILE_SIZE//2),
    (TILE_SIZE*11 + TILE_SIZE//2, TILE_SIZE*2 + TILE_SIZE//2),
    (TILE_SIZE*14 + TILE_SIZE//2, TILE_SIZE*4 + TILE_SIZE//2),
    (TILE_SIZE*16 + TILE_SIZE//2, TILE_SIZE*6 + TILE_SIZE//2),
    (TILE_SIZE*19 + TILE_SIZE//2, TILE_SIZE*10 + TILE_SIZE//2),
    (TILE_SIZE*21 + TILE_SIZE//2, TILE_SIZE*14 + TILE_SIZE//2)
]
