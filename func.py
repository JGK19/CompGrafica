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