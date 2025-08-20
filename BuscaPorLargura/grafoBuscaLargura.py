from collections import deque
import numpy as np

class BuscaLargura():
    def __init__(self, linhas=3, colunas=3):
        self.linhas = linhas
        self.colunas = colunas
    
    def criar_matriz(self):
        """Cria uma matriz 3x3, com números entre 0 à 9"""
        matriz_preenchida = np.random.randint(10, size=(self.linhas, self.colunas))
        return matriz_preenchida
    
    def main(self):
        self.criar_matriz()
        visitados: set = set()
        fila: deque = deque()
        comprimento = 0
        
        # Enquanto a fila não for vazia
        while fila:
            pass
        