# Biblioteca nativa do python, que já vem instalada por padrAo quando baixamos o python
import math

# 1. Definimos fazer com os 20 pontos, pois com menos seria díficil de demonstar o algorítmo e não teriamos margem de modificação do código pro senhor poder testar
coordenadas = {
    'A': (0, 0),   'B': (2, 4),   'C': (3, 1),   'D': (5, 6),   'E': (6, 3),
    'F': (8, 8),   'G': (8, 2),   'H': (11, 5),  'I': (10, 0),  'J': (13, 2),
    'K': (14, 7),  'L': (16, 4),  'M': (15, 9),  'N': (18, 11), 'O': (19, 6),
    'P': (21, 2),  'Q': (22, 8),  'R': (24, 5),  'S': (23, 12), 'T': (26, 10)
}

# 2. Aqui a gente define as conexões entre os pontos, se formos fazer no papel vai dar um grafo enorme ou podemos fazer uma árvore de busca;
grafo = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'E', 'G', 'I'],
    'D': ['B', 'F', 'H'],
    'E': ['B', 'C', 'F', 'H', 'G'],
    'F': ['D', 'E', 'K', 'M'],
    'G': ['C', 'E', 'I', 'J'],
    'H': ['D', 'E', 'K', 'L', 'J'],
    'I': ['C', 'G', 'J'],
    'J': ['G', 'H', 'I', 'L', 'P'],
    'K': ['F', 'H', 'M', 'L', 'N'],
    'L': ['H', 'J', 'K', 'O', 'P'],
    'M': ['F', 'K', 'N', 'S'],
    'N': ['K', 'M', 'S', 'Q'],
    'O': ['L', 'Q', 'R', 'P'],
    'P': ['J', 'L', 'O', 'R'],
    'Q': ['N', 'O', 'S', 'R', 'T'],
    'R': ['O', 'P', 'Q', 'T'],
    'S': ['M', 'N', 'Q', 'T'],
    'T': ['Q', 'R', 'S']
}

#  Essa função ajuda a cálcular o h(n), como se fosse uma reta até o destino final;
def heuristica_linha_reta(no_atual, destino):

    x1, y1 = coordenadas[no_atual]
    x2, y2 = coordenadas[destino]
    return math.dist((x1, y1), (x2, y2))

# Aqui fazemos uma função pra calcular o g(n), que basicamente é onde estamos atualmente e ele calculando a distância entre o ponto atual e próximo ponto, ou seja, ONDE ESTAMOS;
def calcular_distancia(no1, no2):
    x1, y1 = coordenadas[no1]
    x2, y2 = coordenadas[no2]
    return math.dist((x1, y1), (x2, y2))

def busca_a_estrela(inicio, destino):
    # abertos = ele armazena as tuplas dos nós que ainda náo foram explorados: (f_n, no_atual)
    abertos = [(0, inicio)] 
    # CASO necessite, ele armazena o caminho que já foi percorrido/explorado, para poder voltar
    veio_de = {}
    
    # g_n = g()
    g_n = {inicio: 0}
    
    while abertos:
        # Ordenando a lista pra sempre pegar o nó com O MENOR CUSTO REAL, nesse casog(n)
        abertos.sort(key=lambda x: x[0])
        custo_atual_f, atual = abertos.pop(0)
        
        # Aqui é onde a gente testa, se a gente chegou no destino final, nesse caso SE: ATUAL == DESTINO printf("É TETRA")
        if atual == destino:
            caminho = []
            while atual in veio_de:
                caminho.append(atual)
                atual = veio_de[atual]
            caminho.append(inicio)
            return caminho[::-1], g_n[destino] # Basicamente aqui a gente tá retornando o caminho encontrado e o custo total real g(n) do destino final, que é o custo acumulado para chegar lá
        
        # Aqui a gente expande e dá aquela explorada nos vizinhos do nó atual, pra sabermos se existe um caminho melhor
        for vizinho in grafo[atual]:
            # uma estimativa do g(n) cuto real, pra saber se é um caminho melhor ou não
            custo_g_tentativa = g_n[atual] + calcular_distancia(atual, vizinho)
            
            # Comparativo pra ver se a busca encontra uma possbilidade nova ou mais curta até o nó vizinho
            if vizinho not in g_n or custo_g_tentativa < g_n[vizinho]:
                veio_de[vizinho] = atual
                g_n[vizinho] = custo_g_tentativa
                
                # Função HEURÍSTICA DO A*: f(n) = g(n) + h(n)
                f_n = custo_g_tentativa + heuristica_linha_reta(vizinho, destino)
                abertos.append((f_n, vizinho))
                
    return None, 0 
''' 
    só por desencargo de consciência, caso não encontre um caminho, ele retorna None e 0, mas nesse caso específico da atividade e do problema, 
    a gente tem certeza que existe um caminho entre A e T, então isso é mais uma formalidade do que uma necessidade real
'''

# Definindo a origem e o destino, origem = A e destino = T
origem = 'A'
destino = 'T'
caminho, custo_total = busca_a_estrela(origem, destino)

print("\n===============================\nRESULTADO DA BUSCA A*\n===============================\n")
print(f"Origem: {origem} {coordenadas[origem]}")
print(f"Destino: {destino} {coordenadas[destino]}\n")
if caminho:
    print(f"O Melhor Caminho encontrado foi: {' -> '.join(caminho)}")
    print(f"Custo total real g(n): {custo_total:.2f}\n")
else:
    print("R A P A I Z, reveja esses parâmetros lá em cima, tá certo isso aí não")