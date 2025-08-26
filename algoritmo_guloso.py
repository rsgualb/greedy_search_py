# Algoritmo Guloso
# Vai levar em conta o caminho que tem o menor valor de heurística e não o menor valor de aresta (distâncias)
# Para a busca gulosa, as distâncias são irrelevantes e poderiam ser removidas

import matplotlib.pyplot as plt
import networkx as nx
from collections import deque
import heapq # Fila de prioridade


# Dicionários
caminhos_grafo = {
    'Goiânia': {'Anápolis': 55, 'Brasília': 210, 'Uberlândia': 325, 'Cuiabá': 900},
    'Anápolis': {'Goiânia': 55, 'Brasília': 150, 'Palmas': 780},
    'Brasília': {'Goiânia': 210, 'Anápolis': 150, 'Montes Claros': 440, 'Belo Horizonte': 740},
    'Uberlândia': {'Goiânia': 325, 'Belo Horizonte': 540, 'São Paulo': 590, 'Catalão': 120},
    'Catalão': {'Uberlândia': 120},
    'São Paulo': {'Uberlândia': 590, 'Rio de Janeiro': 430, 'Campo Grande': 1000},
    'Rio de Janeiro': {'São Paulo': 430, 'Belo Horizonte': 440},
    'Belo Horizonte': {'Brasília': 740, 'Uberlândia': 540, 'Rio de Janeiro': 440, 'Montes Claros': 420},
    'Montes Claros': {'Brasília': 440, 'Belo Horizonte': 420},
    'Campo Grande': {'São Paulo': 1000, 'Cuiabá': 710},
    'Cuiabá': {'Goiânia': 900, 'Campo Grande': 710},
    'Palmas': {'Anápolis': 780}
}

heuristica = {
    'Goiânia': 810,
    'Anápolis': 800,
    'Brasília': 870,
    'Uberlândia': 490,
    'Catalão': 650,
    'São Paulo': 0,  # Como o objetivo final é sp, a heurística para o objetivo final vale 0
    'Rio de Janeiro': 360,
    'Belo Horizonte': 500,
    'Montes Claros': 870,
    'Campo Grande': 890,
    'Cuiabá': 1330,
    'Palmas': 1580
}

#Greedy_search
def busca_gulosa(grafo, inicio, final, heuristica):
    fila = [(heuristica[inicio], inicio, [])]
    visitados = set()

    while fila:
        _, vertice, caminho_gs = heapq.heappop(fila)

        if vertice == final:
            return caminho_gs + [vertice]
        
        if vertice not in visitados:
            visitados.add(vertice)

            for vizinho in grafo[vertice]:
                if vizinho not in visitados:
                    heapq.heappush(fila, (heuristica[vizinho], vizinho, caminho_gs + [vertice]))
    return None
        

caminho_gs = busca_gulosa(caminhos_grafo, 'Brasília', 'São Paulo', heuristica)

# Verificando a distância para mostrar a diferença entre a busca de custo uniforme
if caminho_gs:
    custo_total_gs = 0

    for i in range(len(caminho_gs) - 1):
        cidade_atual = caminho_gs[i]
        proxima_cidade = caminho_gs[i+1]

        # Busca a distância entre a cidade atual e a próxima no dicionário
        distancia = caminhos_grafo[cidade_atual][proxima_cidade]
        custo_total_gs += distancia

    caminho_formatado_gs = " -> ".join(caminho_gs)
    print(f"Caminho encontrado: {caminho_formatado_gs}, com custo de {custo_total_gs} km.")

else:
    print("Não foi possível encontrar um caminho com a busca gulosa.")




# Geração do Gráfico 

# Cria a tela (Figure) e a área de desenho (Axes) de uma vez só.
fig, ax = plt.subplots(figsize=(15, 10))

# Cria um grafo vazio
G = nx.Graph()

# Adiciona as arestas e seus pesos a partir do dicionário
for cidade, vizinho in caminhos_grafo.items():
    for vizinho, distancia in vizinho.items():
        G.add_edge(cidade, vizinho, weight=distancia)

pos = nx.spring_layout(G, seed=42, k=0.8)

# Desenha as arestas antes com uma cor padrão
nx.draw(
    G,
    pos,
    ax=ax,
    with_labels=True,
    node_color='cyan',
    node_size=3000,
    edge_color='grey',
    font_size=10,
    font_weight='bold',
    font_color ='black'
)


# Adiciona os pesos nas arestas
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(
    G,
    pos,
    edge_labels=edge_labels,
    ax=ax,
    font_color='blue',
    font_size=9
)

# Destaque nas arestas
if caminho_gs:
    arestas_do_caminho = list(zip(caminho_gs[:-1], caminho_gs[1:]))
    nx.draw_networkx_edges(
        G,
        pos,
        edgelist=arestas_do_caminho,
        ax=ax,
        edge_color='red',
        width=3
    )



# Define o título
ax.set_title("Visualização do Grafo", fontsize=16)

# Mostra o resultado final
plt.show()