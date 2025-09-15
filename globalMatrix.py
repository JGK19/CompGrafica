import numpy as np

class globalMatrix:
    def __init__(self, matrix):
        self.MATRIX = matrix
        self.lastUpdate = [matrix]
    
    def updateMatrix(self, matrix):
        self.MATRIX = self.MATRIX @ matrix
        self.lastUpdate.append(matrix)
    
    def backMatrix(self):
        A = np.linalg.inv(self.lastUpdate[-1])
        self.lastUpdate.pop()
        self.MATRIX = self.MATRIX @ A
    
    def rebackMatrix(self):
        self.MATRIX = self.MATRIX @ self.lastUpdate

    def getMatrix(self):
        return self.MATRIX

MATRIX = globalMatrix(np.array([[1,0,0],[0,1,0],[0,0,1]]))
