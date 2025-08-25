# Atividade: Algoritmos de Busca em Inteligência Artificial

### Enunciado

Faça uma comparação entre os algoritmos:

- busca em largura, busca por profundidade e busca por lista uniforme 
- busca não informada com busca informada
- estudo o funcionamento do algoritmo de Busca A


Cite onde cada um desses algoritmos são utilizados

---

### 1. Comparação entre Busca em Largura, Profundidade e Custo Uniforme

Estes algoritmos são como diferentes estratégias para encontrar algo.

* **Busca em Largura (BFS):** Você explora os grafos **nível por nível**. Primeiro, verifica todas as saídas da sala onde você está, depois todas as saídas das salas vizinhas, e assim por diante. É uma busca "aberta", que garante encontrar o caminho mais curto.
* **Busca por Profundidade (DFS):** Você escolhe um caminho e vai **até o fim**. Se for um beco sem saída, você volta e tenta outro caminho. É uma busca "focada", que explora um ramo de cada vez.
* **Busca por Custo Uniforme (UCS):** Aqui, o que importa não é o caminho mais curto, mas o mais "barato". Imagine que cada caminho tem um custo (por exemplo, tempo ou combustível). Você sempre vai para a próxima sala que custa menos, não importa se ela é mais longe ou mais perto.

| Característica | Busca em Largura | Busca por Profundidade | Busca por Custo Uniforme |
| :--- | :--- | :--- | :--- |
| **Estratégia** | Explora por níveis | Explora em profundidade | Explora pelo menor custo |
| **Encontra o melhor?** | Sim, o caminho mais curto | Não, pode encontrar um caminho longo | Sim, o caminho mais barato |
| **Uso de Memória**| Gasta muita memória | Gasta pouca memória | Gasta bastante memória |
| **É bom para...** | Encontrar o caminho mais rápido | Resolver labirintos ou jogos | Encontrar a rota mais barata |

---

### 2. Busca Não Informada vs. Busca Informada

A principal diferença entre a busca não informada e a busca informada é a utilização de conhecimento extra para guiar a procura.

* **Busca Não Informada:**
    * **O que é:** Um algoritmo que explora o espaço de busca sem qualquer informação sobre a localização do objetivo.
    * **Estratégia:** Testa os caminhos de forma cega e sistemática até encontrar o destino.
    * **Exemplos:** Busca em Largura, Busca por Profundidade e Busca por Custo Uniforme.

* **Busca Informada:**
    * **O que é:** Um algoritmo que utiliza uma **heurística** (uma dica inteligente) para estimar a distância até o objetivo.
    * **Estratégia:** Prioriza a exploração de caminhos que parecem ser mais promissores.
    * **Exemplo:** O algoritmo de Busca A\*.

| Característica | Busca Não Informada | Busca Informada |
| :--- | :--- | :--- |
| **Conhecimento Utilizado** | Apenas a estrutura do problema | Heurística (conhecimento extra) |
| **Direcionamento da Busca**| "Cega" e sistemática | Guiada em direção ao objetivo |
| **Eficiência** | Geralmente menos eficiente | Geralmente mais eficiente |

---

### 3. O Funcionamento do Algoritmo de Busca A\*

O algoritmo de Busca A\* (A-estrela) é um dos mais eficientes e populares algoritmos de busca informada. Ele encontra o caminho de menor custo entre um ponto inicial e um objetivo, combinando a busca pelo menor custo com uma estimativa de proximidade.

O funcionamento do A\* é baseado na função de avaliação **f(n)**, calculada para cada nó **n**:

$$f(n) = g(n) + h(n)$$

* **g(n):** Representa o **custo real** do caminho percorrido desde o nó inicial até o nó atual **n**. É o custo "histórico" acumulado.
* **h(n):** É a **heurística**, uma **estimativa** do custo do caminho do nó atual **n** até o objetivo. Esta estimativa é a "dica" que guia a busca em direção ao destino.
* **f(n):** É o **custo total estimado** do caminho que vai do início ao fim, passando pelo nó **n**. O algoritmo sempre prioriza o nó com o menor valor de **f(n)**.

**Como o Algoritmo A\* Funciona (Passo a Passo):**

1.  O algoritmo utiliza uma **fila de prioridade** para armazenar os nós a serem explorados. Essa fila é organizada com base no valor de **f(n)**, do menor para o maior.
2.  A cada passo, o algoritmo retira da fila o nó com o menor **f(n)**.
3.  Ele verifica se o nó retirado é o objetivo. Se for, o caminho foi encontrado.
4.  Se não for, ele gera todos os nós vizinhos. Para cada vizinho, calcula o seu novo **g(n)** e **f(n)**.
5.  Os vizinhos são adicionados (ou atualizados) na fila de prioridade, garantindo que o próximo nó a ser explorado seja sempre o que parece ser mais promissor.

---

### 4. Onde Cada Algoritmo é Usado

* **Busca em Largura (BFS):**
    * **Uso:** Em redes sociais, para encontrar a "menor conexão" entre duas pessoas. Em "rastreadores" de internet que exploram páginas de um site.
* **Busca por Profundidade (DFS):**
    * **Uso:** Para resolver jogos como Sudoku, em que você tenta uma solução e, se não der certo, volta e tenta outra. Também em análise de grafos para encontrar conexões.
* **Busca por Custo Uniforme (UCS):**
    * **Uso:** Em sistemas que precisam encontrar a rota mais barata, como em redes de computadores onde o "custo" pode ser a latência (o tempo que a informação leva para chegar).
* **Busca A\*:**
    * **Uso:** O exemplo mais comum é em **jogos**, para fazer personagens encontrarem o caminho mais curto. Em sistemas de **navegação GPS**, para encontrar a rota mais rápida. Também é muito usado em **robótica** para planeamento de movimento.