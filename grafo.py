#Carregando o grafo Amazon Ratings e representadno em CSR.

from array import array

def carregar_grafo(caminho):
    #Lê o .edges e devolve (offsets, neighbors, n_usuarios, n_produtos).
    n_usuarios = n_produtos = 0
    graus = None

    # Passe 1: lê o cabeçalho e conta o grau de cada nó
    with open(caminho) as f:
        for linha in f:
            c = linha[0]
            if c == "%":
                partes = linha[1:].split()
                if len(partes) == 3 and all(p.isdigit() for p in partes):
                    _, n_usuarios, n_produtos = map(int, partes)
                    graus = array("i", [0]) * (n_usuarios + n_produtos)
                continue
            if c == "\n":
                continue
            partes = linha.split(",", 2)
            u = int(partes[0]) - 1
            p = n_usuarios + int(partes[1]) - 1
            graus[u] += 1
            graus[p] += 1

    if graus is None:
        raise ValueError("cabeçalho '% arestas usuarios produtos' não encontrado")

    # offsets = soma acumulada dos graus
    n = n_usuarios + n_produtos
    offsets = array("i", [0]) * (n + 1)
    for v in range(n):
        offsets[v + 1] = offsets[v] + graus[v]

    # Passe 2: preenche neighbors (cada aresta entra nas duas direções)
    neighbors = array("i", [0]) * offsets[n]
    prox = offsets[:n]  # cópia: próxima posição livre de cada nó
    with open(caminho) as f:
        for linha in f:
            c = linha[0]
            if c == "%" or c == "\n":
                continue
            partes = linha.split(",", 2)
            u = int(partes[0]) - 1
            p = n_usuarios + int(partes[1]) - 1
            neighbors[prox[u]] = p
            prox[u] += 1
            neighbors[prox[p]] = u
            prox[p] += 1

    return offsets, neighbors, n_usuarios, n_produtos


def vizinhos(offsets, neighbors, v):
    return neighbors[offsets[v]:offsets[v + 1]]


def grau(offsets, v):
    return offsets[v + 1] - offsets[v]


def eh_usuario(v, n_usuarios):
    return v < n_usuarios