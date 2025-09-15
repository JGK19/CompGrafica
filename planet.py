import pygame
import numpy as np

from interfaceBody import Body

from globalMatrix import MATRIX
from func import rotacao_2d_ponto

class Planet(Body):
    def __init__(self, radius, color, pos, selfUpdate=1, sonUpdate=1):
        self.radius = radius
        self.color = color
        self.pos = pos

        self.selfUpdate = selfUpdate
        self.sonUpdate = sonUpdate

        self.orbita = []

    def execute(self, screen, theta, pos=(0,0)):
        matrix = rotacao_2d_ponto(self.selfUpdate*theta, pos[0], pos[1])
        MATRIX.updateMatrix(matrix)
        new_pos = MATRIX.getMatrix() @ self.pos
        pygame.draw.circle(screen, self.color, (new_pos[0], new_pos[1]), self.radius)

        for p in self.orbita:
            p.execute(screen, self.sonUpdate*theta, self.pos)
        
        MATRIX.backMatrix()

    def add(self, body):
        self.orbita.append(body)