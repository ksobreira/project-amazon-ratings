import os
import sys
import time

import grafo
import graus
import componentes
import bipartido_ciclos

CAMINHO_PADRAO = "data/amazon-ratings.edges"
ANALISES = [
    ("Problema: Calcular graus dos vértices", graus),
    ("Problema: Componentes conexos", componentes),
    ("Problema: Bipartição e detecção de ciclos", bipartido_ciclos),
]


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else CAMINHO_PADRAO

    if not os.path.isfile(caminho):
        print(f"Arquivo não encontrado: {caminho}")
        print("Baixe o dataset (veja o README.txt) e coloque em data/amazon-ratings.edges.")
        return

    print("Inicializando o carregamento de dados do grafo...")
    inicio = time.perf_counter()
    offsets, neighbors, n_usuarios, n_produtos = grafo.carregar_grafo(caminho)
    n = len(offsets) - 1
    print(f"Quantidade de usuários: {n_usuarios} | Quantidade de produtos: {n_produtos} | Nós: {n}")
    print(f"Quantidade de arestas: {len(neighbors) // 2}")
    print(f"Tempo de carregamento: {time.perf_counter() - inicio:.1f}s")

    for titulo, modulo in ANALISES:
        print(f"\n{titulo}")
        inicio = time.perf_counter()
        modulo.executar_analise(offsets, neighbors, n_usuarios)
        print(f"\nTempo: {time.perf_counter() - inicio:.1f}s")


if __name__ == "__main__":
    main()