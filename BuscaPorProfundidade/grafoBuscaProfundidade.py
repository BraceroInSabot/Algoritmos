import numpy as np

class BuscaProfundidade():
    def __init__(self, linhas=3, colunas=3):
        super().__init__() 
        self.linhas = linhas
        self.colunas = colunas

    def criar_matriz(self):
        """Cria uma matriz com números aleatórios."""
        matriz_preenchida = np.random.randint(10, size=(self.linhas, self.colunas))
        print("Matriz criada:\n", matriz_preenchida)
        return matriz_preenchida
    
    def execDFS(self):
        matriz = self.criar_matriz()
        visitado = set()
        return self._DFS(matriz, 0, 0, visitado)

    def _DFS(self, matriz, linha, coluna, visitado):
        if linha < 0 or coluna < 0 or linha >= self.linhas or coluna >= self.colunas:
            return 0
        if (linha, coluna) in visitado:
            return 0

        if linha == self.linhas - 1 and coluna == self.colunas - 1:
            return 1

        visitado.add((linha, coluna))
        print(f"Visitando: ({linha}, {coluna}) - Visitados: {visitado}")

        caminhos = 0
        caminhos += self._DFS(matriz, linha + 1, coluna, visitado)
        caminhos += self._DFS(matriz, linha - 1, coluna, visitado)
        caminhos += self._DFS(matriz, linha, coluna + 1, visitado)
        caminhos += self._DFS(matriz, linha, coluna - 1, visitado)
        
        visitado.remove((linha, coluna))
        return caminhos
