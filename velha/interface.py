import tkinter as tk
from algoritmos import melhor_jogada_comparacao, verificar_vitoria, verificar_empate

# =========================
# VARIÁVEIS
# =========================
tabuleiro = [" "] * 9
botoes = []
modo_jogo = None
jogador_atual = "X"


# =========================
# STATUS
# =========================
def atualizar_status(txt, cor="#2c3e50"):
    status.set(txt)
    label_status.config(fg=cor)


# =========================
# INICIAR JOGO
# =========================
def iniciar_jogo():
    global modo_jogo

    modo_jogo = modo_var.get()

    if modo_jogo == "":
        atualizar_status("Selecione um modo!", "#e74c3c")
        return

    menu_frame.pack_forget()
    jogo_frame.pack()

    reset()


# =========================
# CLIQUE
# =========================
def clicar(pos):
    global jogador_atual

    if tabuleiro[pos] != " ":
        return

    # =========================
    # PVP
    # =========================
    if modo_jogo == "PVP":
        tabuleiro[pos] = jogador_atual
        cor = "#e74c3c" if jogador_atual == "X" else "#2980b9"
        botoes[pos].config(text=jogador_atual, fg=cor)

        if verificar_vitoria(tabuleiro, jogador_atual):
            atualizar_status(f"Jogador {jogador_atual} venceu!", "#27ae60")
            return

        if verificar_empate(tabuleiro):
            atualizar_status("Empate!", "#f39c12")
            return

        jogador_atual = "O" if jogador_atual == "X" else "X"
        atualizar_status(f"Vez do jogador {jogador_atual}")

    # =========================
    # IA
    # =========================
    elif modo_jogo == "IA":

        # Jogador
        tabuleiro[pos] = "X"
        botoes[pos].config(text="X", fg="#e74c3c")

        if verificar_vitoria(tabuleiro, "X"):
            atualizar_status("Você venceu!", "#27ae60")
            return

        if verificar_empate(tabuleiro):
            atualizar_status("Empate!", "#f39c12")
            return

        atualizar_status("Vez da IA", "#7f8c8d")
        janela.update()

        # IA joga com comparação
        jogada, nos_sem, nos_com, tempo_sem, tempo_com = melhor_jogada_comparacao(tabuleiro)

        tabuleiro[jogada] = "O"
        botoes[jogada].config(text="O", fg="#2980b9")

        diferenca = nos_sem - nos_com

        if verificar_vitoria(tabuleiro, "O"):
            atualizar_status(f"""
IA venceu

SEM PODA: {nos_sem} estados | {tempo_sem:.5f}s
COM PODA: {nos_com} estados | {tempo_com:.5f}s

Economia: {diferenca} estados
""", "#c0392b")
            return

        if verificar_empate(tabuleiro):
            atualizar_status(f"""
Empate

SEM PODA: {nos_sem} estados | {tempo_sem:.5f}s
COM PODA: {nos_com} estados | {tempo_com:.5f}s

Economia: {diferenca} estados
""", "#f39c12")
            return

        atualizar_status(f"""
Sua vez (X)

SEM PODA: {nos_sem} estados | {tempo_sem:.5f}s
COM PODA: {nos_com} estados | {tempo_com:.5f}s

Economia: {diferenca} estados
""")


# =========================
# RESET
# =========================
def reset():
    global tabuleiro, jogador_atual
    tabuleiro = [" "] * 9
    jogador_atual = "X"

    for b in botoes:
        b.config(text="")

    if modo_jogo == "PVP":
        atualizar_status("Vez do jogador X")
    else:
        atualizar_status("Sua vez (X)")


# =========================
# VOLTAR MENU
# =========================
def voltar_menu():
    jogo_frame.pack_forget()
    menu_frame.pack()
    atualizar_status("Selecione o modo e clique em Play")


# =========================
# INTERFACE
# =========================
janela = tk.Tk()
janela.title("Jogo da Velha IA")
janela.geometry("700x700")
janela.config(bg="#ecf0f1")

# =========================
# MENU
# =========================
menu_frame = tk.Frame(janela, bg="#ecf0f1")
menu_frame.pack(pady=50)

titulo = tk.Label(menu_frame, text="Jogo da Velha",
                  font=("Arial", 22, "bold"), bg="#ecf0f1")
titulo.pack(pady=20)

modo_var = tk.StringVar()

tk.Radiobutton(menu_frame, text="Humano vs IA",
               variable=modo_var, value="IA",
               font=("Arial", 12), bg="#ecf0f1").pack()

tk.Radiobutton(menu_frame, text="Humano vs Humano",
               variable=modo_var, value="PVP",
               font=("Arial", 12), bg="#ecf0f1").pack()

tk.Button(menu_frame, text="Play",
          font=("Arial", 14, "bold"),
          bg="#2ecc71", fg="white",
          padx=20, pady=5,
          command=iniciar_jogo).pack(pady=20)


# =========================
# JOGO
# =========================
jogo_frame = tk.Frame(janela, bg="#ecf0f1")

status = tk.StringVar()
status.set("Selecione o modo")

label_status = tk.Label(jogo_frame, textvariable=status,
                        font=("Arial", 11), bg="#ecf0f1")
label_status.pack(pady=5)

frame_tabuleiro = tk.Frame(jogo_frame, bg="#2c3e50", padx=5, pady=5)
frame_tabuleiro.pack(pady=20)

for i in range(9):
    btn = tk.Button(frame_tabuleiro,
                    text="",
                    width=4,
                    height=2,
                    font=("Arial", 24, "bold"),
                    bg="#bdc3c7",
                    activebackground="#95a5a6",
                    bd=2,
                    relief="solid",
                    command=lambda i=i: clicar(i))
    btn.grid(row=i//3, column=i%3, padx=5, pady=5)
    botoes.append(btn)

tk.Button(jogo_frame, text="Reiniciar",
          font=("Arial", 12),
          bg="#3498db", fg="white",
          command=reset).pack(pady=5)

tk.Button(jogo_frame, text="Voltar ao Menu",
          command=voltar_menu).pack()

janela.mainloop()