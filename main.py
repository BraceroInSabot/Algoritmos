from BuscaPorLargura.grafoBuscaLargura import BuscaLargura
import numpy as np



class Algoritmos(BuscaLargura):
    
    def __init__(self, linhas=3, colunas=3):
        super().__init__(linhas, colunas)
        
    def BFS(self):
        return super().BFS()

def main():
    teste = Algoritmos(matriz=[4, 2])
    teste = teste.criar_matriz()
    return 1

if __name__ == '__main__':
    main()