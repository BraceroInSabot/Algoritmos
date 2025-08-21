from BuscaPorLargura.grafoBuscaLargura import BuscaLargura
from BuscaPorProfundidade.grafoBuscaProfundidade import BuscaProfundidade
import numpy as np

class Algoritmos(BuscaLargura, BuscaProfundidade):
    
    def __init__(self, linhas=3, colunas=3):
        super().__init__(linhas, colunas)
        
    def BFS(self):
        return super().execBFS()
    
    def DFS(self):
        return super().execDFS()


def main():
    # return Algoritmos().BFS()
    return Algoritmos().DFS()
    

if __name__ == '__main__':
    main()