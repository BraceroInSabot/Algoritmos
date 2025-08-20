from BuscaPorLargura.grafoBuscaLargura import BuscaLargura

class Algoritmos(BuscaLargura):
    
    def __init__(self, matriz=None):
        super().__init__(matriz)
        
    def BFS(self):
        return super().BFS()

def main():
    print(BuscaLargura())
    return 1

if __name__ == '__main__':
    main()