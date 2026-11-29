import os
import sys
import time

import grafo
import graus
import componentes
import bipartido_ciclos
import distancias

CAMINHO_PADRAO = "data/amazon-ratings.edges"
ANALISES = [
    ("Problema: Calcular graus dos vértices", graus),
    ("Problema: Componentes conexos", componentes),
    ("Problema: Bipartição e detecção de ciclos", bipartido_ciclos),
    ("Problema: Seis graus de separação", distancias),
]


def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else CAMINHO_PADRAO

    try:
        id_origem = int(sys.argv[2]) if len(sys.argv) > 2 else None
        id_destino = int(sys.argv[3]) if len(sys.argv) > 3 else None
    except ValueError:
        print("Os IDs dos usuários devem ser números inteiros.")
        return

    if (id_origem is None) != (id_destino is None):
        print("Informe os dois IDs de usuários.")
        return

    if id_origem is not None and (id_origem <= 0 or id_destino <= 0):
        print("Os IDs dos usuários devem ser maiores que zero.")
        return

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

    if id_origem is not None:
        print("\nProblema: Menor caminho entre dois usuários")

        inicio = time.perf_counter()

        distancias.executar_caminho_especifico(
            offsets,
            neighbors,
            n_usuarios,
            id_origem,
            id_destino
        )

        print(f"\nTempo: {time.perf_counter() - inicio:.1f}s")

if __name__ == "__main__":
    main()