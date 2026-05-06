import time

nos_visitados = 0


def verificar_vitoria(tabuleiro, jogador):
    combinacoes = [
        [0,1,2],[3,4,5],[6,7,8],
        [0,3,6],[1,4,7],[2,5,8],
        [0,4,8],[2,4,6]
    ]
    return any(tabuleiro[a]==tabuleiro[b]==tabuleiro[c]==jogador for a,b,c in combinacoes)


def verificar_empate(tabuleiro):
    return " " not in tabuleiro



# MINIMAX SEM PODA
def minimax_sem_poda(tabuleiro, profundidade, maximizando):
    global nos_visitados
    nos_visitados += 1

    if verificar_vitoria(tabuleiro, "O"):
        return 10 - profundidade
    if verificar_vitoria(tabuleiro, "X"):
        return profundidade - 10
    if verificar_empate(tabuleiro):
        return 0

    if maximizando:
        melhor = -float("inf")
        for i in range(9):
            if tabuleiro[i] == " ":
                tabuleiro[i] = "O"
                valor = minimax_sem_poda(tabuleiro, profundidade+1, False)
                tabuleiro[i] = " "
                melhor = max(melhor, valor)
        return melhor
    else:
        melhor = float("inf")
        for i in range(9):
            if tabuleiro[i] == " ":
                tabuleiro[i] = "X"
                valor = minimax_sem_poda(tabuleiro, profundidade+1, True)
                tabuleiro[i] = " "
                melhor = min(melhor, valor)
        return melhor



# MINIMAX COM PODA
def minimax(tabuleiro, profundidade, maximizando, alpha, beta):
    global nos_visitados
    nos_visitados += 1

    if verificar_vitoria(tabuleiro, "O"):
        return 10 - profundidade
    if verificar_vitoria(tabuleiro, "X"):
        return profundidade - 10
    if verificar_empate(tabuleiro):
        return 0

    if maximizando:
        melhor = -float("inf")
        for i in range(9):
            if tabuleiro[i] == " ":
                tabuleiro[i] = "O"
                valor = minimax(tabuleiro, profundidade+1, False, alpha, beta)
                tabuleiro[i] = " "
                melhor = max(melhor, valor)
                alpha = max(alpha, melhor)
                if beta <= alpha:
                    break
        return melhor
    else:
        melhor = float("inf")
        for i in range(9):
            if tabuleiro[i] == " ":
                tabuleiro[i] = "X"
                valor = minimax(tabuleiro, profundidade+1, True, alpha, beta)
                tabuleiro[i] = " "
                melhor = min(melhor, valor)
                beta = min(beta, melhor)
                if beta <= alpha:
                    break
        return melhor



# MELHOR JOGADA + COMPARACAO
def melhor_jogada_comparacao(tabuleiro):

    # SEM PODA
    global nos_visitados
    nos_visitados = 0

    inicio = time.time()

    melhor_valor = -float("inf")
    jogada = None

    for i in range(9):
        if tabuleiro[i] == " ":
            tabuleiro[i] = "O"
            valor = minimax_sem_poda(tabuleiro, 0, False)
            tabuleiro[i] = " "

            if valor > melhor_valor:
                melhor_valor = valor
                jogada = i

    tempo_sem = time.time() - inicio
    nos_sem = nos_visitados

    # COM PODA 
    nos_visitados = 0
    inicio = time.time()

    melhor_valor = -float("inf")
    jogada = None

    for i in range(9):
        if tabuleiro[i] == " ":
            tabuleiro[i] = "O"
            valor = minimax(tabuleiro, 0, False, -float("inf"), float("inf"))
            tabuleiro[i] = " "

            if valor > melhor_valor:
                melhor_valor = valor
                jogada = i

    tempo_com = time.time() - inicio
    nos_com = nos_visitados

    return jogada, nos_sem, nos_com, tempo_sem, tempo_com