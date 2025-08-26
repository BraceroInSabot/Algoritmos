from BuscaPorLargura.grafoBuscaLargura import BuscaLargura
from BuscaPorProfundidade.grafoBuscaProfundidade import BuscaProfundidade
from BuscaPorCustoUniforme.grafoBuscaPorCustoUniforme import BuscaCustoUniforme
from BuscaAEstrela.BuscaAEstrela import BuscaAEstrela
import numpy as np

class Algoritmos(BuscaLargura, BuscaProfundidade, BuscaCustoUniforme, BuscaAEstrela):
    
    def __init__(self, linhas=3, colunas=3):
        super().__init__(linhas, colunas)
        
    def BFS(self):
        return super().execBFS()
    
    def DFS(self):
        return super().execDFS()
    
    def UCS(self):
        return super().execUCS()
    
    def AEstrela(self):
        return super().execAEstrela()


def main():
    # return Algoritmos().BFS()
    # return Algoritmos().DFS()
    # return Algoritmos().UCS()
    return Algoritmos().AEstrela()


if __name__ == '__main__':
    main()