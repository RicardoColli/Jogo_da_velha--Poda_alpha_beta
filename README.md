# Jogo da Velha com Minimax e Poda Alfa-Beta

## Descrição

Este projeto implementa o **Jogo da Velha (Tic-Tac-Toe)** com uma Inteligência Artificial baseada no algoritmo **Minimax**, utilizando também a **poda alfa-beta** para otimização.

A aplicação possui interface gráfica desenvolvida com **Tkinter**, permitindo jogar nos modos:

* Humano vs IA (obrigatório)
* Humano vs Humano (opcional)

Além disso, o sistema compara o desempenho entre:

* Minimax sem poda
* Minimax com poda alfa-beta

---

## Algoritmos Utilizados

###  Minimax

O algoritmo Minimax simula todas as jogadas possíveis do jogo, assumindo que:

* A IA (**"O"**) sempre busca maximizar o resultado
* O jogador (**"X"**) sempre busca minimizar o resultado

A decisão é tomada com base na melhor jogada possível considerando todas as possibilidades futuras.

---

###  Poda Alfa-Beta

A poda alfa-beta é uma otimização do Minimax que evita a exploração de ramos desnecessários da árvore de busca.

Ela utiliza dois limites:

* **Alpha (α):** melhor valor encontrado pelo jogador maximizador
* **Beta (β):** pior valor que o minimizador pode forçar

Quando `beta <= alpha`, o algoritmo interrompe a exploração daquele ramo.

✔ Reduz significativamente o número de estados analisados
✔ Mantém a mesma qualidade da decisão

---

##  Funcionalidades

* Interface gráfica intuitiva com Tkinter
* Dois modos de jogo:

  * Humano vs IA
  * Humano vs Humano
* Exibição de:

  * Estados visitados (com e sem poda)
  * Tempo de execução
  * Economia de estados
* Reinício da partida
* Menu inicial com seleção de modo

---

##  Comparação de Desempenho

Durante o jogo contra a IA, o sistema exibe:

* Número de estados analisados **sem poda**
* Número de estados analisados **com poda**
* Tempo de execução de ambos
* Diferença (economia)

Isso permite visualizar claramente o ganho de eficiência da poda alfa-beta.

---

##  Tecnologias Utilizadas

* Python 3
* Tkinter (interface gráfica)

## 🎮 Como Jogar

1. Escolha o modo de jogo:

   * Humano vs IA
   * Humano vs Humano

2. Clique em **Play**

3. Faça sua jogada clicando no tabuleiro

4. A IA responderá automaticamente (modo IA)

---

## Estrutura do Projeto

```
📁 projeto
 ├── interface.py        # Interface gráfica
 ├── algoritmos.py       # Minimax e poda alfa-beta
 
```


## Conceitos Aplicados

* Busca em árvore
* Inteligência Artificial
* Minimax
* Poda Alfa-Beta
* Backtracking
* Análise de desempenho

---

##  Conclusão

A utilização da poda alfa-beta demonstrou uma redução significativa no número de estados explorados e no tempo de execução, mantendo a mesma qualidade das decisões do algoritmo Minimax.

Isso torna a abordagem muito mais eficiente, especialmente em problemas com maior espaço de busca.

---

##  Autor

Desenvolvido por **Ricardo Colli e Marcos Abreu**

---

##  Licença

Este projeto é apenas para fins acadêmicos.
