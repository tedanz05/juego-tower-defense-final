import pygame, math, random
from settings import *
from utils import mostrar_texto, posicion_click
from clases.torre import TorreArea, TorreUnico
from clases.enemigo import Enemigo
from clases.proyectil import Proyectil
from clases.enemigo2 import Enemigo2

pygame.init()
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Tower Defense")
clock = pygame.time.Clock()
fuente = pygame.font.Font(None, 36)

# ===== Cargar imágenes =====
torre_base_img = pygame.image.load("assets/images/torre_base.png").convert_alpha()
torre_canon_area_img = pygame.image.load("assets/images/torre_canon_area.png").convert_alpha()
torre_canon_unico_img = pygame.image.load("assets/images/torre_canon_unico.png").convert_alpha()
enemigo_img = pygame.image.load("assets/images/enemigo.png").convert_alpha()
enemigo2_img = pygame.image.load("assets/images/enemigo2.png").convert_alpha()
fondo_mapa = pygame.image.load("assets/images/fondo_mapa.png").convert()
fondo_mapa = pygame.transform.scale(fondo_mapa, (ANCHO, ALTO))

# ===== Cargar sonidos =====
sonido_mejora = pygame.mixer.Sound("assets/sounds/mejora.wav")
sonido_disparo = pygame.mixer.Sound("assets/sounds/disparo.wav")

# ===== Camino y slots =====
camino = [(10,530), (220,530), (220,250), (500,250), (500,630), (840,630), (840,450), (1100,450), (1200,450), (1300,450)]
slots_torres = [(130,300), (1000,360), (600,740), (380,400), (600,270), (768,500), (1350,560), (1000,630)]

# ===== Función de menú principal =====
def menu_principal():
    menu = True
    while menu:
        pantalla.fill((30,30,30))
        mostrar_texto("Tower Defense", ANCHO//2-100, ALTO//4, pantalla, fuente)
        mx, my = pygame.mouse.get_pos()

        # Botones
        boton_iniciar = pygame.Rect(ANCHO//2-75, ALTO//2-25, 150, 50)
        boton_salir = pygame.Rect(ANCHO//2-75, ALTO//2+50, 150, 50)
        pygame.draw.rect(pantalla, (50,200,50), boton_iniciar)
        pygame.draw.rect(pantalla, (200,50,50), boton_salir)
        mostrar_texto("Iniciar", boton_iniciar.x+35, boton_iniciar.y+10, pantalla, fuente)
        mostrar_texto("Salir", boton_salir.x+40, boton_salir.y+10, pantalla, fuente)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if boton_iniciar.collidepoint((mx,my)):
                    menu = False
                elif boton_salir.collidepoint((mx,my)):
                    pygame.quit()
                    exit()

        pygame.display.flip()
        clock.tick(FPS)

# ===== Función de pantalla Game Over =====
def pantalla_game_over():
    gameover = True
    while gameover:
        pantalla.fill((0,0,0))
        mostrar_texto("GAME OVER", ANCHO//2-100, ALTO//4, pantalla, fuente)
        mx, my = pygame.mouse.get_pos()

        # Botones
        boton_reintentar = pygame.Rect(ANCHO//2-100, ALTO//2-25, 200, 50)
        boton_salir = pygame.Rect(ANCHO//2-100, ALTO//2+50, 200, 50)
        pygame.draw.rect(pantalla, (50,200,50), boton_reintentar)
        pygame.draw.rect(pantalla, (200,50,50), boton_salir)
        mostrar_texto("Jugar otra vez", boton_reintentar.x+25, boton_reintentar.y+10, pantalla, fuente)
        mostrar_texto("Salir", boton_salir.x+75, boton_salir.y+10, pantalla, fuente)

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if boton_reintentar.collidepoint((mx,my)):
                    gameover = False
                    jugar()  # Reinicia el juego
                elif boton_salir.collidepoint((mx,my)):
                    pygame.quit()
                    exit()

        pygame.display.flip()
        clock.tick(FPS)

# ===== Función principal del juego =====
def jugar():
    # ===== Variables de juego =====
    torres, enemigos, proyectiles = [], [], []
    dinero = 150
    vidas = 10
    seleccionando_torre = False
    slot_seleccionado = None
    interfaz_torre = False
    torre_seleccionada = None
    oleada = 0
    enemigos_restantes = 0
    contador_spawn = 0
    enemigos_por_oleada = 5
    dificultad = 1.5

    ejecutando = True
    while ejecutando:
        clock.tick(FPS)
        pantalla.blit(fondo_mapa, (0,0))

        # ===== Oleadas enemigos 1 =====
        if enemigos_restantes == 0 and len(enemigos) == 0:
            oleada += 1
            enemigos_restantes = enemigos_por_oleada + oleada * 2

        if enemigos_restantes > 0:
            contador_spawn += 1
            if contador_spawn > 60:
                vida = int(7 + (oleada * 20) * dificultad)
                velocidad = 0.6 + 0.4 * (oleada - 1)
                # Spawn aleatorio entre enemigo1 y enemigo2
                if random.random() < 0.5:
                    enemigos.append(Enemigo(camino, vida, velocidad, recompensa=20))
                else:
                    vida2 = int(vida * 0.6)  # menos vida
                    velocidad2 = velocidad * 2.7  # más rápido
                    enemigos.append(Enemigo2(camino, vida2, velocidad2, recompensa=15))
                enemigos_restantes -= 1
                contador_spawn = 0

        # ===== Eventos =====
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                exit()
            if evento.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                # ===== Selección de torre nueva =====
                if seleccionando_torre and slot_seleccionado:
                    if math.hypot(mouse_pos[0]-(slot_seleccionado[0]-30), mouse_pos[1]-slot_seleccionado[1])<25:
                        if dinero >= 100 and all(t.pos!=(slot_seleccionado[0], slot_seleccionado[1]) for t in torres):
                            torres.append(TorreArea(slot_seleccionado[0], slot_seleccionado[1], torre_base_img, torre_canon_area_img, sonido_disparo))
                            dinero -= 100
                        seleccionando_torre = False
                        slot_seleccionado = None
                    elif math.hypot(mouse_pos[0]-(slot_seleccionado[0]+30), mouse_pos[1]-slot_seleccionado[1])<25:
                        if dinero >= 100 and all(t.pos!=(slot_seleccionado[0], slot_seleccionado[1]) for t in torres):
                            torres.append(TorreUnico(slot_seleccionado[0], slot_seleccionado[1], torre_base_img, torre_canon_unico_img, sonido_disparo))
                            dinero -= 100
                        seleccionando_torre = False
                        slot_seleccionado = None
                    elif slot_seleccionado[0]-20 <= mouse_pos[0] <= slot_seleccionado[0]+20 and slot_seleccionado[1]+40 <= mouse_pos[1] <= slot_seleccionado[1]+60:
                        seleccionando_torre = False
                        slot_seleccionado = None

                # Interfaz torre existente
                elif interfaz_torre and torre_seleccionada:
                    if math.hypot(mouse_pos[0]-(torre_seleccionada.pos[0]-30), mouse_pos[1]-torre_seleccionada.pos[1])<25:
                        if dinero >= torre_seleccionada.precio_mejora:
                            dinero -= torre_seleccionada.precio_mejora
                            torre_seleccionada.mejorar()
                            sonido_mejora.play()
                        interfaz_torre = False
                        torre_seleccionada = None
                    elif math.hypot(mouse_pos[0]-(torre_seleccionada.pos[0]+30), mouse_pos[1]-torre_seleccionada.pos[1])<25:
                        dinero += torre_seleccionada.vender()
                        torres.remove(torre_seleccionada)
                        interfaz_torre = False
                        torre_seleccionada = None
                    else:
                        interfaz_torre = False
                        torre_seleccionada = None

                # Clic en torre existente
                else:
                    clicked_on_torre = False
                    for t in torres:
                        if math.hypot(mouse_pos[0]-t.pos[0], mouse_pos[1]-t.pos[1]) < TILE_SIZE//2:
                            interfaz_torre = True
                            torre_seleccionada = t
                            clicked_on_torre = True
                            break
                    if not clicked_on_torre:
                        for s in slots_torres:
                            if math.hypot(mouse_pos[0]-s[0], mouse_pos[1]-s[1])<TILE_SIZE and all(t.pos!=(s[0],s[1]) for t in torres):
                                seleccionando_torre = True
                                slot_seleccionado = s

        # ===== Actualizar enemigos =====
        for e in enemigos[:]:
            resultado = e.mover()
            if resultado=="llego": vidas-=1
            if not e.vivo:
                dinero += getattr(e, "recompensa", 5)
                enemigos.remove(e)

        # ===== Actualizar torres =====
        for t in torres:
            t.actualizar(enemigos, proyectiles)

        # ===== Actualizar proyectiles =====
        for p in proyectiles[:]:
            p.mover()
            if not p.activo: proyectiles.remove(p)

        # ===== Dibujar slots =====
        for s in slots_torres:
            if all(t.pos!=(s[0],s[1]) for t in torres):
                pygame.draw.circle(pantalla,(100,200,100), s, 20,2)

        # ===== Dibujar torres y cañones =====
        for t in torres:
            rect_base = t.base_img.get_rect(center=t.pos)
            pantalla.blit(t.base_img, rect_base)
            enemigos_en_rango = [e for e in enemigos if e.vivo and math.hypot(e.pos[0]-t.pos[0], e.pos[1]-t.pos[1]) <= t.rango]
            if enemigos_en_rango:
                enemigo_cercano = min(enemigos_en_rango, key=lambda e: math.hypot(e.pos[0]-t.pos[0], e.pos[1]-t.pos[1]))
                dx = enemigo_cercano.pos[0]-t.pos[0]
                dy = enemigo_cercano.pos[1]-t.pos[1]
                angulo = math.degrees(math.atan2(-dy, dx))
                canon_rotado = pygame.transform.rotate(t.canon_img, angulo)
                rect_canon = canon_rotado.get_rect(center=t.pos)
                pantalla.blit(canon_rotado, rect_canon)
            else:
                rect_canon = t.canon_img.get_rect(center=t.pos)
                pantalla.blit(t.canon_img, rect_canon)

        # ===== Dibujar enemigos con barra de vida =====
        for e in enemigos:
            img = enemigo2_img if isinstance(e, Enemigo2) else enemigo_img
            e.dibujar(pantalla, img)
            
            barra_ancho = 40
            barra_alto = 6
            x = e.pos[0] - barra_ancho // 2
            y = e.pos[1] - img.get_height() // 2 - 10
            pygame.draw.rect(pantalla, (255,0,0), (x, y, barra_ancho, barra_alto))
            vida_proporcional = e.vida / e.vida_max
            pygame.draw.rect(pantalla, (0,255,0), (x, y, int(barra_ancho * vida_proporcional), barra_alto))

        # ===== Dibujar proyectiles =====
        for p in proyectiles: p.dibujar(pantalla)

        # ===== Dibujar HUD y ruedas de selección =====
        if seleccionando_torre and slot_seleccionado:
            pygame.draw.circle(pantalla,(50,50,200),(slot_seleccionado[0]-30,slot_seleccionado[1]),25)
            pygame.draw.circle(pantalla,(200,50,50),(slot_seleccionado[0]+30,slot_seleccionado[1]),25)
            pygame.draw.rect(pantalla, (150,150,150), (slot_seleccionado[0]-20, slot_seleccionado[1]+40, 40, 20))
            fuente_peque = pygame.font.Font(None,20)
            pantalla.blit(fuente_peque.render("Salir", True, (0,0,0)), (slot_seleccionado[0]-18, slot_seleccionado[1]+42))
            pantalla.blit(fuente_peque.render("Area",True,(255,255,255)), (slot_seleccionado[0]-45,slot_seleccionado[1]+30))
            pantalla.blit(fuente_peque.render("Rápida",True,(255,255,255)), (slot_seleccionado[0]+15,slot_seleccionado[1]+30))

        if interfaz_torre and torre_seleccionada:
            pygame.draw.circle(pantalla,(50,200,50),(torre_seleccionada.pos[0]-30,torre_seleccionada.pos[1]),25)
            pygame.draw.circle(pantalla,(200,50,50),(torre_seleccionada.pos[0]+30,torre_seleccionada.pos[1]),25)
            fuente_peque = pygame.font.Font(None,20)
            pantalla.blit(fuente_peque.render("Mejorar",True,(255,255,255)), (torre_seleccionada.pos[0]-50,torre_seleccionada.pos[1]+30))
            pantalla.blit(fuente_peque.render("Vender",True,(255,255,255)), (torre_seleccionada.pos[0]+10,torre_seleccionada.pos[1]+30))

        mostrar_texto(f"Dinero: {dinero}",10,10,pantalla,fuente)
        mostrar_texto(f"Vidas: {vidas}",10,40,pantalla,fuente)
        mostrar_texto(f"Oleada: {oleada}",10,70,pantalla,fuente)

        pygame.display.flip()

        if vidas <= 0:
            pantalla_game_over()
            ejecutando = False

# ===== Mostrar menú principal antes de iniciar el juego =====
menu_principal()
jugar()
