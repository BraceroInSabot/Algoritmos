import heapq
import numpy as np

class BuscaCustoUniforme:
    def __init__(self, linhas=3, colunas=3):
        super().__init__() 
        self.linhas = linhas
        self.colunas = colunas

    def criar_matriz(self):
        """Cria uma matriz com custos de 1 a 9."""
        matriz = np.random.randint(1, 10, size=(self.linhas, self.colunas))
        print(matriz)
        return matriz

    def dentro_limites(self, x, y):
        return 0 <= x < self.linhas and 0 <= y < self.colunas

    def execUCS(self):
        """Busca o caminho de menor custo usando UCS."""
        
        matriz = self.criar_matriz()

        fila = [(matriz[0][0], 0, 0, [(0, 0)])]
        visitado = {}

        movimentos = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while fila:
            custo, x, y, caminho = heapq.heappop(fila)

            if (x, y) == (self.linhas - 1, self.colunas - 1):
                print(f"Caminho encontrado: {caminho}")
                print(f"Custo total: {custo}")
                return caminho, custo

            if (x, y) in visitado and visitado[(x, y)] <= custo:
                continue

            visitado[(x, y)] = custo

            for dx, dy in movimentos:
                nx, ny = x + dx, y + dy
                if self.dentro_limites(nx, ny):
                    novo_custo = custo + matriz[nx][ny]
                    heapq.heappush(fila, (novo_custo, nx, ny, caminho + [(nx, ny)]))

        print("Nenhum caminho encontrado.")
        return None, float('inf')
