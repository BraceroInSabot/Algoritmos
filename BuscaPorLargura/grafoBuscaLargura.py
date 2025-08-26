from collections import deque
import numpy as np

class BuscaLargura():
    def __init__(self, linhas=3, colunas=3):
        super().__init__() 
        self.linhas = linhas
        self.colunas = colunas
    
    def criar_matriz(self):
        """Cria uma matriz 3x3, com números entre 0 à 9."""
        matriz_preenchida = np.random.randint(10, size=(self.linhas, self.colunas))
        print(matriz_preenchida)
        return matriz_preenchida
    
    def execBFS(self):
        """Executa o processo de busca por largura."""
        matriz = self.criar_matriz()
        visitados: set = set()
        fila: deque = deque()
        
        fila.append((0, 0, 0)) 
        visitados.add((0, 0))
        
        adjacentes = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while fila:
            print(f'{'-'*125}\nFila: {fila}\nVisitados: {visitados}')

            linha, coluna, profundidade = fila.popleft()

            print(f'Nó visitado: {matriz[linha, coluna]}')

            print(f'Profundidade: {profundidade}')
            if (linha, coluna) == (self.linhas - 1, self.colunas - 1):
                return profundidade

            for x, y in adjacentes:
                x_linha, y_linha = linha + x, coluna + y

                if 0 <= x_linha < self.linhas and 0 <= y_linha < self.colunas and (x_linha, y_linha) not in visitados:
                    fila.append((x_linha, y_linha, profundidade + 1))  
                    visitados.add((x_linha, y_linha))
                   
        return -1
    