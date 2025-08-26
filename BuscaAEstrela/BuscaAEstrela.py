import numpy as np
import heapq

class BuscaAEstrela():
    def __init__(self, linhas=3, colunas=3):
        """
        Inicializa a classe com as dimensões da matriz.
        """
        super().__init__() 
        self.linhas = linhas
        self.colunas = colunas
        self.destino_linha = linhas - 1
        self.destino_coluna = colunas - 1

    def _calcular_distancia_manhattan(self, linha, coluna):
        """
        Calcula a heurística: distância de Manhattan até o destino.
        """
        return abs(linha - self.destino_linha) + abs(coluna - self.destino_coluna)

    def criar_matriz(self):
        """
        Cria uma matriz com números aleatórios (custos).
        """
        matriz_preenchida = np.random.randint(1, 10, size=(self.linhas, self.colunas))
        print("Matriz criada (valores = custo):\n", matriz_preenchida)
        return matriz_preenchida
    
    def execAEstrela(self):
        """
        Método principal que executa a Busca A*.
        Retorna o custo mínimo do caminho ou -1 se for inacessível.
        """
        matriz = self.criar_matriz()
        
        # Fila de prioridade: (f_custo, g_custo, linha, coluna)
        # O A* prioriza o nó com o menor f_custo.
        fila_prioridade = []
        
        # Dicionário para armazenar o custo real (g_custo) mínimo para cada célula
        g_custos = {}
        
        # Inicialização
        custo_inicial_g = matriz[0][0]
        custo_inicial_h = self._calcular_distancia_manhattan(0, 0)
        custo_inicial_f = custo_inicial_g + custo_inicial_h
        
        # Adiciona o nó inicial à fila
        heapq.heappush(fila_prioridade, (custo_inicial_f, custo_inicial_g, 0, 0))
        g_custos[(0, 0)] = custo_inicial_g
        
        print("Iniciando Busca A*...")
        
        while fila_prioridade:
            # Extrai o nó com o menor f_custo da fila
            f_atual, g_atual, linha, coluna = heapq.heappop(fila_prioridade)
            
            print(f"Visitando: ({linha}, {coluna}) | f: {f_atual}, g: {g_atual}")
            
            # Condição de parada: se a posição atual for o destino
            if linha == self.destino_linha and coluna == self.destino_coluna:
                print("Caminho de menor custo encontrado!")
                return g_atual
            
            # Se já encontramos um caminho mais barato, ignoramos
            if g_atual > g_custos.get((linha, coluna), float('inf')):
                continue
            
            # Define os movimentos possíveis
            movimentos = [
                (linha + 1, coluna), (linha - 1, coluna),
                (linha, coluna + 1), (linha, coluna - 1)
            ]
            
            # Explora os vizinhos
            for prox_linha, prox_coluna in movimentos:
                # Verifica se o vizinho está dentro dos limites da matriz
                if 0 <= prox_linha < self.linhas and 0 <= prox_coluna < self.colunas:
                    # Calcula o novo custo real para o vizinho
                    novo_g_custo = g_atual + matriz[prox_linha][prox_coluna]
                    
                    # Se o novo caminho é mais barato
                    if novo_g_custo < g_custos.get((prox_linha, prox_coluna), float('inf')):
                        g_custos[(prox_linha, prox_coluna)] = novo_g_custo
                        novo_h_custo = self._calcular_distancia_manhattan(prox_linha, prox_coluna)
                        novo_f_custo = novo_g_custo + novo_h_custo
                        
                        heapq.heappush(fila_prioridade, (novo_f_custo, novo_g_custo, prox_linha, prox_coluna))
                        print(f"   Adicionando à fila: ({prox_linha}, {prox_coluna}) | f: {novo_f_custo}, g: {novo_g_custo}")
                        
        print("Não foi possível encontrar um caminho para o destino.")
        return -1
