import tkinter as tk
from tkinter import messagebox
import random

# Bancos de dados temáticos
objetos = [
    ("🐶", "Cachorro"), ("🐱", "Gato"), ("🍎", "Maçã"), ("🚗", "Carro"), 
    ("🐘", "Elefante"), ("☀️", "Sol"), ("🍕", "Pizza"), ("⚽", "Bola"), 
    ("🍦", "Sorvete"), ("🚀", "Foguete"), ("🦒", "Girafa"), ("🚲", "Bicicleta")
]

emocoes = [
    ("😀", "Feliz"), ("😢", "Triste"), ("😡", "Bravo"), ("😴", "Sono"),
    ("😮", "Surpreso"), ("😎", "Legal"), ("🤢", "Nojo"), ("🤔", "Dúvida"),
    ("🥳", "Festa"), ("🥶", "Frio"), ("😱", "Medo"), ("🥰", "Amor")
]

cores_formas = [
    ("🟥", "Quadrado"), ("🔺", "Triângulo"), ("🔵", "Círculo"), ("⭐", "Estrela"),
    ("💎", "Diamante"), ("🧡", "Laranja"), ("💚", "Verde"), ("💜", "Roxo"),
    ("🟡", "Amarelo"), ("🖤", "Preto"), ("⚪", "Branco"), ("🛑", "Octógono")
]

class JogoEducativoCompleto:
    def __init__(self, root):
        self.root = root
        self.root.title("Jogo Educativo Inclusivo")
        self.root.geometry("500x750")
        self.root.configure(bg="#F0F0F0")
        self.mostrar_tela_inicial()

    def mostrar_tela_inicial(self):
        for widget in self.root.winfo_children(): widget.destroy()
        tk.Label(self.root, text="ESCOLHA O MODO", font=("Arial", 20, "bold"), bg="#F0F0F0").pack(pady=30)
        
        modos = [
            ("MODO SENSORIAL 💙", "#B3E5FC", "sensorial"),
            ("5-6 ANOS 🌱", "#C8E6C9", "facil"),
            ("7-8 ANOS 🌟", "#FFF9C4", "medio"),
            ("9-10 ANOS ⚡", "#FFCCBC", "dificil")
        ]

        for texto, cor, modo in modos:
            tk.Button(self.root, text=texto, font=("Arial", 13, "bold"), bg=cor, width=28, height=2,
                      relief="flat", command=lambda m=modo: self.iniciar_jogo(m)).pack(pady=10)

    def iniciar_jogo(self, modo):
        self.modo = modo
        self.pontos = 0
        self.fase_atual = "objetos"
        self.timer_rodando = None
        
        if modo == "sensorial":
            self.cor_fundo = "#E3F2FD"
            self.tempo_maximo = 0
        elif modo == "facil":
            self.cor_fundo = "#F1F8E9"
            self.tempo_maximo = 0
        else:
            self.cor_fundo = "#F0F0F0"
            self.tempo_maximo = 12 if modo == "medio" else 6

        self.montar_tela_jogo()
        self.nova_pergunta()

    def montar_tela_jogo(self):
        for widget in self.root.winfo_children(): widget.destroy()
        self.root.configure(bg=self.cor_fundo)

        self.label_fase = tk.Label(self.root, text="", font=("Arial", 11, "bold"), bg="white", fg="#555", padx=10)
        self.label_fase.pack(pady=10)

        self.label_pontos = tk.Label(self.root, text="Pontos: 0", font=("Arial", 14), bg=self.cor_fundo)
        self.label_pontos.pack()

        self.label_tempo = tk.Label(self.root, text="", font=("Arial", 12, "bold"), bg=self.cor_fundo)
        if self.tempo_maximo > 0: self.label_tempo.pack()

        self.label_desenho = tk.Label(self.root, text="", font=("Segoe UI Emoji", 120), bg=self.cor_fundo)
        self.label_desenho.pack(pady=20)

        self.botoes = []
        for i in range(3):
            btn = tk.Button(self.root, text="", font=("Arial", 16), width=20, height=2, 
                            relief="groove", bg="white", command=lambda i=i: self.verificar_resposta(i))
            btn.pack(pady=8)
            self.botoes.append(btn)

        tk.Button(self.root, text="Sair", font=("Arial", 9), bg="#DDD", 
                  command=self.mostrar_tela_inicial).pack(side="bottom", pady=20)

    def nova_pergunta(self):
        self.root.configure(bg=self.cor_fundo)
        
        # Lógica de transição de fases
        if self.pontos < 40:
            self.fase_atual = "objetos"
            lista_usada = objetos
            nome_exibicao = "OBJETOS E ANIMAIS"
        elif self.pontos < 80:
            self.fase_atual = "emocoes"
            lista_usada = emocoes
            nome_exibicao = "RECONHECENDO EMOÇÕES"
        else:
            self.fase_atual = "cores_formas"
            lista_usada = cores_formas
            nome_exibicao = "CORES E FORMAS"

        self.label_fase.config(text=f" FASE: {nome_exibicao} ")

        if self.timer_rodando: self.root.after_cancel(self.timer_rodando)
        if self.tempo_maximo > 0:
            self.tempo_restante = self.tempo_maximo
            self.iniciar_contagem()

        self.pergunta_atual = random.choice(lista_usada)
        self.label_desenho.config(text=self.pergunta_atual[0])

        opcoes = [self.pergunta_atual[1]]
        outros = [item[1] for item in lista_usada if item[1] != self.pergunta_atual[1]]
        opcoes.extend(random.sample(outros, 2))
        random.shuffle(opcoes)

        for i in range(3):
            texto = opcoes[i].upper() if self.modo in ["sensorial", "facil"] else opcoes[i]
            self.botoes[i].config(text=texto, state="normal", bg="white", fg="black")

    def iniciar_contagem(self):
        self.label_tempo.config(text=f"Tempo: {self.tempo_restante}s")
        if self.tempo_restante > 0:
            self.tempo_restante -= 1
            self.timer_rodando = self.root.after(1000, self.iniciar_contagem)
        else:
            self.feedback_erro("O tempo acabou!")

    def verificar_resposta(self, indice):
        escolha = self.botoes[indice].cget("text").capitalize()
        if escolha == self.pergunta_atual[1]:
            self.pontos += 10
            self.label_pontos.config(text=f"Pontos: {self.pontos}")
            self.root.configure(bg="#C8E6C9")
            self.root.after(600, self.nova_pergunta)
        else:
            if self.modo == "sensorial":
                self.botoes[indice].config(state="disabled", bg="#ECEFF1")
            else:
                self.feedback_erro(f"Era o(a) {self.pergunta_atual[1]}!")

    def feedback_erro(self, msg):
        self.root.configure(bg="#FFCDD2")
        messagebox.showinfo("Aviso", msg)
        self.nova_pergunta()

if __name__ == "__main__":
    root = tk.Tk()
    app = JogoEducativoCompleto(root)
    root.mainloop()