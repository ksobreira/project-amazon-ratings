"""Ideia 4 - Triângulos com Bipartidos, da onde?."""

#Objetivo: Descobrir se os vértices podem ser divididos em dois grupos

from array import array
from collections import deque


SEM_COR = -1
COR_A = 0
COR_B = 1

def verificar_bipartido_bfs(offsets, neighbors):

    n = len(offsets) - 1
    cores = array("b", [SEM_COR]) * n

    for inicio in range(n):
        if cores[inicio] != SEM_COR or offsets[inicio] == offsets[inicio + 1]:
            continue

        cores[inicio] = COR_A
        fila = deque([inicio])

        while fila:
            v = fila.popleft()
            cor_v = cores[v]
            cor_oposta = COR_B if cor_v == COR_A else COR_A

            for i in range(offsets[v], offsets[v + 1]):
                w = neighbors[i]
                if cores[w] == SEM_COR:
                    cores[w] = cor_oposta
                    fila.append(w)
                elif cores[w] == cor_v:
                    return False, cores, (v, w)

    return True, cores, None


def existe_ciclo_dfs_iterativo(offsets, neighbors):
    n = len(offsets) - 1
    visitado = bytearray(n)

    for inicio in range(n):
        if visitado[inicio] or offsets[inicio] == offsets[inicio + 1]:
            continue

        pilha = [(inicio, -1)]
        visitado[inicio] = 1

        while pilha:
            v, pai = pilha.pop()

            for i in range(offsets[v], offsets[v + 1]):
                w = neighbors[i]
                if not visitado[w]:
                    visitado[w] = 1
                    pilha.append((w, v))
                elif w != pai:
                    return True

    return False


def _menor_ciclo_da_origem(offsets, neighbors, origem, menor_local):
    n = len(offsets) - 1
    distancia = array("i", [-1]) * n
    pai = array("i", [-1]) * n

    distancia[origem] = 0
    fila = deque([origem])

    while fila:
        v = fila.popleft()
        dist_v = distancia[v]

        if menor_local is not None and (2 * dist_v) >= menor_local:
            break

        pai_v = pai[v]
        for i in range(offsets[v], offsets[v + 1]):
            w = neighbors[i]
            if distancia[w] == -1:
                distancia[w] = dist_v + 1
                pai[w] = v
                fila.append(w)
            elif w != pai_v and pai[w] != v:
                tamanho = dist_v + distancia[w] + 1
                if menor_local is None or tamanho < menor_local:
                    menor_local = tamanho

    return menor_local


def menor_ciclo_bfs(offsets, neighbors, limite_origens=None):
    n = len(offsets) - 1
    menor_geral = None
    origens_testadas = 0

    for origem in range(n):
        if offsets[origem] == offsets[origem + 1]:
            continue
        if limite_origens is not None and origens_testadas >= limite_origens:
            break

        origens_testadas += 1
        if menor_geral == 3:
            return 3

        menor_geral = _menor_ciclo_da_origem(offsets, neighbors, origem, menor_geral)

    return menor_geral


def _descrever_no(v, n_usuarios):
    if v < n_usuarios:
        return f"usuário {v + 1} (índice {v})"
    return f"produto {v - n_usuarios + 1} (índice {v})"


def executar_analise(offsets, neighbors, n_usuarios, limite_origens=2000):
    eh_bipartido, cores, conflito = verificar_bipartido_bfs(offsets, neighbors)
    tem_ciclo = existe_ciclo_dfs_iterativo(offsets, neighbors)
    menor = menor_ciclo_bfs(offsets, neighbors, limite_origens=limite_origens)

    print("Algoritmo bipartição: 2-coloração com BFS iterativa")
    print(f"É bipartido (usuário-produto)? {'Sim' if eh_bipartido else 'Não'}")

    if eh_bipartido:
        grupo_a = sum(1 for c in cores if c == COR_A)
        grupo_b = sum(1 for c in cores if c == COR_B)
        isolados = sum(1 for c in cores if c == SEM_COR)
        print(f"Partição A: {grupo_a} nós | Partição B: {grupo_b} nós | Isolados: {isolados}")
    elif conflito is not None:
        u, w = conflito
        print(f"Conflito de coloração entre {_descrever_no(u, n_usuarios)} e {_descrever_no(w, n_usuarios)}")

    print("\nAlgoritmo de ciclos: DFS iterativo (pilha explícita)")
    print(f"Possui ciclos? {'Sim' if tem_ciclo else 'Não'}")

    if menor is not None:
        print(f"Menor ciclo encontrado (amostra de até {limite_origens} origens): {menor} arestas")
    else:
        print(f"Nenhum ciclo encontrado na amostra de até {limite_origens} origens")

    print(
        "\nNota sobre 'triângulos': em um grafo bipartido puro (arestas apenas entre "
        "usuário e produto), triângulos (ciclos ímpares de tamanho 3) não existem; "
        "o menor ciclo possível em um bipartido não trivial tem tamanho par (ex.: 4)."
    )