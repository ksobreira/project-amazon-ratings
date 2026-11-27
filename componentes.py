"""Ideia 2 - Componentes conexos."""
from array import array
from collections import deque


def componentes_conexos(offsets, neighbors):
    n = len(offsets) - 1
    comp = array("i", [-1]) * n
    tamanhos = []
    for s in range(n):
        if comp[s] != -1:
            continue
        c = len(tamanhos)
        comp[s] = c
        tam = 1
        fila = deque([s])
        while fila:
            v = fila.popleft()
            for i in range(offsets[v], offsets[v + 1]):
                w = neighbors[i]
                if comp[w] == -1:
                    comp[w] = c
                    tam += 1
                    fila.append(w)
        tamanhos.append(tam)
    return comp, tamanhos


def maior_componente(tamanhos):
    c = max(range(len(tamanhos)), key=tamanhos.__getitem__)
    return c, tamanhos[c]


def executar_analise(offsets, neighbors, n_usuarios):
    n = len(offsets) - 1
    comp, tamanhos = componentes_conexos(offsets, neighbors)
    c, maior = maior_componente(tamanhos)
    usuarios_gigante = sum(1 for v in range(n_usuarios) if comp[v] == c)

    print("Algoritmo: BFS iterativa")
    print(f"Componentes conexos: {len(tamanhos)}")
    print(f"Maior componente: {maior} nós ({100 * maior / n:.2f}% do grafo)")
    print(f"Usuários: {usuarios_gigante} | Produtos: {maior - usuarios_gigante}")

    hist = {}
    for t in tamanhos:
        hist[t] = hist.get(t, 0) + 1
    outros = sorted((t for t in hist if t != maior), reverse=True)
    print(f"\nFora do gigante: {len(tamanhos) - 1} componentes")
    print("Maiores componentes restantes (tamanho: quantidade):",
          ", ".join(f"{t}: {hist[t]}" for t in outros[:5]))
    print(f"Componentes de tamanho 2 (1 usuário + 1 produto): {hist.get(2, 0)}")