import pygame
import sys
import numpy as np

def main():
    pygame.init()

    largura, altura = 800, 600
    tela = pygame.display.set_mode((largura, altura))
    pygame.display.set_caption("")

    FPS = 60
    clock = pygame.time.Clock()


    rodando = True


    while rodando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:  
                rodando = False

        tela.fill((0, 0, 0))

        korch(tela, (255,0,0), (325, 325), 300, 5)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()

def korch(screen, color, point, length, nivel):
    if nivel == 0:
        triangle(screen, color, point, length)
        return

    korch(screen, color, point, length/2, nivel-1)
    korch(screen, color, (point[0]+(length/2),point[1]), length/2, nivel-1)
    korch(screen, color, (point[0]+(length/4),point[1]-(length/2 * np.sqrt(3)/2)), length/2, nivel-1)

def triangle(screen, color, point, length):
    point2 = (point[0] + length, point[1])
    point3 = rotacao_2d_ponto(-np.pi/3, point[0], point[1]) @ [point2[0], point2[1], 1] 
    point3 = (point3[0],point3[1])
    points = [point, point2, point3]
    pygame.draw.polygon(screen, color, points, 0)

import numpy as np

def rotacao_2d_ponto(theta, xc, yc):
        
    T1 = np.array([
        [1, 0, -xc],
        [0, 1, -yc],
        [0, 0, 1]
    ])
    
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0, 0, 1]
    ])
    
    T2 = np.array([
        [1, 0, xc],
        [0, 1, yc],
        [0, 0, 1]
    ])
    
    M = T2 @ R @ T1
    return M


main()