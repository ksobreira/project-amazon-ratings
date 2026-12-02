AV3 - Resolução de Problemas em Grafos (UNIFOR)
Dataset: Amazon Ratings (Network Repository)

==============================================================
1. DESCRIÇÃO
==============================================================
Modelamos como grafo as avaliações de produtos da Amazon. Os vértices são
usuários e produtos, e cada aresta é uma avaliação (usuário -> produto).
O grafo é bipartido e não direcionado.

Perguntas que o programa responde:
  - Poucos produtos concentram a maioria das avaliações? (graus)
  - A rede é um bloco só ou vários grupos isolados? (componentes conexos)
  - O grafo é realmente bipartido? Existem ciclos? Qual o menor? (bipartição e ciclos)
  - Quantos "saltos" separam dois usuários? Qual o diâmetro aproximado? (distâncias)

Tamanho do grafo: 3.376.972 vértices (2.146.057 usuários + 1.230.915 produtos)
e 5.838.041 arestas.

==============================================================
2. REQUISITOS
==============================================================
- Python 3.8 ou superior
- Nenhuma biblioteca externa e nenhuma biblioteca de grafos. Todos os
  algoritmos foram implementados do zero (módulos array e collections da
  biblioteca padrão).
- Cerca de 200 MB de memória livre.

==============================================================
3. DATASET
==============================================================
1) Baixar amazon-ratings.edges em:
   https://networkrepository.com/amazon-ratings.php
   (ou usar o link compartilhado pelo grupo)
2) Colocar o arquivo em: data/amazon-ratings.edges

A pasta data/ não sobe pro git: o arquivo tem 164 MB, acima do limite do GitHub.

Formato do arquivo: linhas de comentário começando com "%" (a segunda traz
"arestas usuarios produtos"), depois uma aresta por linha:
usuario,produto,nota,timestamp. Os ids de usuários e de produtos são
numerados separadamente, a partir de 1.

==============================================================
4. COMO EXECUTAR
==============================================================
Execução completa (carrega o grafo e roda todas as análises):

    python main.py

Com outro caminho para o arquivo:

    python main.py caminho/para/amazon-ratings.edges

Para também calcular o menor caminho entre dois usuários, informe o caminho
do arquivo e os dois ids (ids do arquivo, de 1 a 2146057):

    python main.py data/amazon-ratings.edges 10662 20898

Tempo aproximado: 45 segundos (a carga leva cerca de 10 s).

==============================================================
5. ESTRUTURA DO PROJETO
==============================================================
main.py             Arquivo principal: carrega o grafo, executa as análises
                    e imprime os resultados.
grafo.py            Leitura do arquivo e representação do grafo em CSR.
graus.py            Graus dos vértices, distribuição e concentração.
componentes.py      Componentes conexos (BFS iterativa).
bipartido_ciclos.py Bipartição (2-coloração) e ciclos.
distancias.py       Distâncias, diâmetro aproximado e BFS bidirecional.
data/               Local do dataset (não versionado).

==============================================================
6. MODELAGEM DO GRAFO
==============================================================
Representação CSR (Compressed Sparse Row), com dois arrays do módulo array:
  - offsets   (tamanho N+1): offsets[v] é onde começam os vizinhos de v.
  - neighbors (tamanho 2*E): vizinhos de todos os nós, em sequência.
Os vizinhos de v ficam em neighbors[offsets[v] : offsets[v+1]] e o grau de v
é offsets[v+1] - offsets[v]. Cada aresta aparece nas duas direções.

Numeração dos nós (usuários e produtos têm ids separados no arquivo):
  - usuário com id u  -> nó (u - 1)
  - produto com id p  -> nó (n_usuarios + p - 1)
Assim, os nós [0, n_usuarios) são usuários e os demais são produtos.

Por que CSR: uma matriz de adjacência teria cerca de 11 trilhões de células,
e listas de listas em Python gastam memória demais. O CSR usa ~60 MB e dá
grau em O(1) e percurso dos vizinhos em O(grau).

Car