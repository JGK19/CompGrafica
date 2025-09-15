import pygame
import sys
import numpy as np

from planet import Planet
from globalMatrix import MATRIX

pygame.init()

largura, altura = 800, 600
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("")

FPS = 60
clock = pygame.time.Clock()

planeta = Planet(10, (255, 0, 0), (400, 400, 1))

p1 = Planet(10, (0, 255, 0), (400, 500, 1), selfUpdate=1.2)
p1.add(Planet(5, (255, 0, 255), (400, 550, 1)))
planeta.add(p1)

p2 = Planet(10, (0, 0, 255), (400, 300, 1), selfUpdate=1.5, sonUpdate=2)
p2.add(Planet(5, (255, 255, 0), (400, 250, 1)))
planeta.add(p2)

theta = 0


rodando = True

while rodando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:  
            rodando = False

    theta+=0.01
    tela.fill((0, 0, 0))
    planeta.execute(tela, theta, (400, 400))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()
