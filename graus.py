
from array import array


def calcular_graus(offsets):
    n = len(offsets) - 1
    graus = array("i", [0]) * n
    for v in range(n):
        graus[v] = offsets[v + 1] - offsets[v]
    return graus


def distribuicao_graus(graus):
    dist = {}
    for g in graus:
        dist[g] = dist.get(g, 0) + 1
    return dist


def top_k(graus, k, inicio, fim):
    nos = sorted(range(inicio, fim), key=graus.__getitem__, reverse=True)[:k]
    return [(v, graus[v]) for v in nos]


def concentracao_top(graus, inicio, fim, percentual):
    valores = sorted(graus[inicio:fim], reverse=True)
    qtd = max(1, int(len(valores) * percentual / 100))
    return sum(valores[:qtd]) / sum(valores)


def executar_analise(offsets, neighbors, n_usuarios):
    graus = calcular_graus(offsets)
    n = len(graus)
    print(f"Soma dos graus: {sum(graus)} (= 2 x arestas)")

    for nome, ini, fim in (("Usuários", 0, n_usuarios), ("Produtos", n_usuarios, n)):
        valores = graus[ini:fim]
        qtd = fim - ini
        dist = distribuicao_graus(valores)
        print(f"\n{nome} ({qtd} nós)")
        print(f"Grau mínimo: {min(valores)} | máximo: {max(valores)} | médio: {sum(valores) / qtd:.2f}")
        print(f"Nós com grau 1: {dist.get(1, 0)} ({100 * dist.get(1, 0) / qtd:.1f}%)")
        top = top_k(graus, 5, ini, fim)
        print("Top 5 (id no arquivo: grau):", ", ".join(f"{v + 1 - ini}: {g}" for v, g in top))
        for pct in (1, 10):
            frac = concentracao_top(graus, ini, fim, pct)
            print(f"Os {pct}% de maior grau concentram {100 * frac:.1f}% das avaliações")