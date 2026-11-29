
from array import array
import componentes


def bfs_distancias(offsets, neighbors, origem):
    """Calcula as menores distâncias a partir de um vértice usando BFS."""
    n = len(offsets) - 1

    distancias = array("i", [-1]) * n
    fila = array("i", [0]) * n

    distancias[origem] = 0
    fila[0] = origem

    inicio = 0
    fim = 1
    mais_distante = origem
    soma = 0

    while inicio < fim:
        v = fila[inicio]
        inicio += 1

        distancia_atual = distancias[v]
        soma += distancia_atual

        for i in range(offsets[v], offsets[v + 1]):
            w = neighbors[i]

            if distancias[w] == -1:
                distancias[w] = distancia_atual + 1
                fila[fim] = w
                fim += 1

                if distancias[w] > distancias[mais_distante]:
                    mais_distante = w

    return distancias, mais_distante, soma, fim


def selecionar_usuarios_amostra(comp, componente, n_usuarios, quantidade=5):
    """Seleciona usuários distribuídos pela lista de usuários do componente."""
    total = sum(1 for v in range(n_usuarios) if comp[v] == componente)

    if total == 0:
        return []

    quantidade = min(quantidade, total)

    alvos = [
        (i * (total - 1)) // (quantidade - 1)
        if quantidade > 1 else 0
        for i in range(quantidade)
    ]

    amostra = []
    posicao = 0
    proximo_alvo = 0

    for v in range(n_usuarios):
        if comp[v] == componente:
            if posicao == alvos[proximo_alvo]:
                amostra.append(v)
                proximo_alvo += 1

                if proximo_alvo == quantidade:
                    break

            posicao += 1

    return amostra


def executar_analise(offsets, neighbors, n_usuarios):
    """Executa a análise de distâncias na maior componente do grafo."""

    n = len(offsets) - 1

    comp, tamanhos = componentes.componentes_conexos(
        offsets, neighbors
    )

    componente, tamanho = componentes.maior_componente(tamanhos)

    amostra = selecionar_usuarios_amostra(
        comp, componente, n_usuarios
    )

    del comp
    del tamanhos

    if not amostra:
        print("Não foi possível selecionar usuários para a análise.")
        return

    print("Algoritmo: BFS iterativa")
    print(f"Maior componente analisada: {tamanho} vértices")
    print(f"Usuários selecionados para a amostra: {len(amostra)}")

    # Primeira BFS: parte do primeiro usuário da amostra.
    dist, extremo, soma, alcancados = bfs_distancias(
        offsets, neighbors, amostra[0]
    )

    media_inicial = soma / alcancados

    print(f"Distância média a partir do primeiro usuário: {media_inicial:.2f}")

    del dist

    # Double Sweep: duas buscas para estimar o diâmetro.
    dist, extremo_final, soma, alcancados = bfs_distancias(
        offsets, neighbors, extremo
    )

    diametro_estimado = dist[extremo_final]

    print(f"Diâmetro estimado (Double Sweep): {diametro_estimado}")

    del dist

    # Calcula a média das distâncias para os demais usuários da amostra.
    medias = [media_inicial]

    for usuario in amostra[1:]:
        dist, _, soma, alcancados = bfs_distancias(
            offsets, neighbors, usuario
        )

        medias.append(soma / alcancados)
        del dist

    media_amostral = sum(medias) / len(medias)

    print(
        f"Distância média estimada na amostra: "
        f"{media_amostral:.2f} arestas"
    )


def busca_bidirecional(offsets, neighbors, origem, destino):
    """Encontra um menor caminho usando BFS a partir dos dois extremos."""
    n = len(offsets) - 1

    if origem == destino:
        return [origem]

    # Guarda os predecessores encontrados por cada lado.
    pai_origem = array("i", [-1]) * n
    pai_destino = array("i", [-1]) * n

    pai_origem[origem] = origem
    pai_destino[destino] = destino

    frente_origem = [origem]
    frente_destino = [destino]

    encontro = -1

    while frente_origem and frente_destino:

        # Expande uma camada a partir da origem.
        proxima = []

        for v in frente_origem:
            for i in range(offsets[v], offsets[v + 1]):
                w = neighbors[i]

                if pai_origem[w] == -1:
                    pai_origem[w] = v
                    proxima.append(w)

                    if pai_destino[w] != -1:
                        encontro = w
                        break

            if encontro != -1:
                break

        if encontro != -1:
            break

        frente_origem = proxima

        # Expande uma camada a partir do destino.
        proxima = []

        for v in frente_destino:
            for i in range(offsets[v], offsets[v + 1]):
                w = neighbors[i]

                if pai_destino[w] == -1:
                    pai_destino[w] = v
                    proxima.append(w)

                    if pai_origem[w] != -1:
                        encontro = w
                        break

            if encontro != -1:
                break

        if encontro != -1:
            break

        frente_destino = proxima

    if encontro == -1:
        return None

    # Reconstrói a primeira metade: origem até o encontro.
    caminho = []
    v = encontro

    while v != origem:
        caminho.append(v)
        v = pai_origem[v]

    caminho.append(origem)
    caminho.reverse()

    # Reconstrói a segunda metade: encontro até o destino.
    v = encontro

    while v != destino:
        v = pai_destino[v]
        caminho.append(v)

    return caminho


def executar_caminho_especifico(offsets, neighbors, n_usuarios,
                                id_origem, id_destino):
    """Recebe IDs originais de usuários e mostra o menor caminho."""

    if not (1 <= id_origem <= n_usuarios):
        print("ID de usuário de origem inválido.")
        return

    if not (1 <= id_destino <= n_usuarios):
        print("ID de usuário de destino inválido.")
        return

    origem = id_origem - 1
    destino = id_destino - 1

    caminho = busca_bidirecional(
        offsets, neighbors, origem, destino
    )

    print("\nAlgoritmo: BFS bidirecional")

    if caminho is None:
        print("Não existe caminho entre os dois usuários.")
        return

    print(f"Menor caminho encontrado: {len(caminho) - 1} arestas")
    print(f"Quantidade de vértices no caminho: {len(caminho)}")

    print("Caminho:")

    for v in caminho:
        if v < n_usuarios:
            print(f"Usuário {v + 1}")
        else:
            print(f"Produto {v - n_usuarios + 1}")

