import tkinter as tk
from tkinter import messagebox
import json
import os
from banco import BancoDeDados
from telas import TelaCadastro, TelaListagem

ARQUIVO_CONFIG = "config.json"

def carregar_config():
    if not os.path.exists(ARQUIVO_CONFIG):
        config_padrao = {"modo_escuro": False}
        salvar_config(config_padrao)
        return config_padrao
    try:
        with open(ARQUIVO_CONFIG, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {"modo_escuro": False}

def salvar_config(config):
    try:
        with open(ARQUIVO_CONFIG, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4)
    except:
        pass

class AdrenalinePDV:
    def __init__(self):
        self.config = carregar_config()
        self.banco = BancoDeDados()
        
        self.janela = tk.Tk()
        self.janela.title("🏋️ ADRENALINE - PDV Academia")
        self.janela.geometry("900x650")
        self.janela.resizable(True, True)
        
        self.aplicar_tema()
        
        # Título
        titulo = tk.Label(self.janela, text="💪 ADRENALINE 💪", font=("Arial", 32, "bold"),
                          bg=self.cor_fundo, fg="#FF6B00")
        titulo.pack(pady=20)
        
        subtitulo = tk.Label(self.janela, text="PDV Auto Atendimento - Academia", 
                             font=("Arial", 14), bg=self.cor_fundo, fg=self.cor_texto)
        subtitulo.pack(pady=5)
        
        # Frame dos botões
        self.frame_botoes = tk.Frame(self.janela, bg=self.cor_fundo)
        self.frame_botoes.pack(expand=True, fill='both', padx=40, pady=40)
        
        self.criar_botoes()
        
    def aplicar_tema(self):
        if self.config["modo_escuro"]:
            self.cor_fundo = "#1e1e1e"
            self.cor_botao1 = "#333333"
            self.cor_botao2 = "#2E7D32"
            self.cor_botao3 = "#E65100"
            self.cor_botao4 = "#C62828"
            self.cor_texto = "white"
        else:
            self.cor_fundo = "#f5f5f5"
            self.cor_botao1 = "#4CAF50"
            self.cor_botao2 = "#2196F3"
            self.cor_botao3 = "#FF9800"
            self.cor_botao4 = "#f44336"
            self.cor_texto = "black"
        
        self.janela.configure(bg=self.cor_fundo)
        if hasattr(self, 'frame_botoes'):
            self.frame_botoes.configure(bg=self.cor_fundo)
    
    def criar_botoes(self):
        for widget in self.frame_botoes.winfo_children():
            widget.destroy()
        
        # Botões grandes estilo PDV
        botoes = [
            ("📦 CADASTRAR", self.abrir_cadastro, self.cor_botao1),
            ("🔍 CONSULTAR", self.abrir_listagem, self.cor_botao2),
            ("🌓 MODO ESCURO/CLARO", self.alternar_modo, self.cor_botao3),
            ("🚪 SAIR", self.sair, self.cor_botao4)
        ]
        
        for i, (texto, comando, cor) in enumerate(botoes):
            btn = tk.Button(
                self.frame_botoes,
                text=texto,
                command=comando,
                font=("Arial", 18, "bold"),
                bg=cor,
                fg="white",
                width=20,
                height=3,
                relief=tk.RAISED,
                bd=3
            )
            btn.grid(row=i//2, column=i%2, padx=25, pady=25, sticky="nsew")
        
        for i in range(2):
            self.frame_botoes.grid_rowconfigure(i, weight=1)
            self.frame_botoes.grid_columnconfigure(i, weight=1)
    
    def abrir_cadastro(self):
        self.janela.withdraw()
        TelaCadastro(self.janela, self.banco, self.config)
    
    def abrir_listagem(self):
        self.janela.withdraw()
        TelaListagem(self.janela, self.banco, self.config)
    
    def alternar_modo(self):
        self.config["modo_escuro"] = not self.config["modo_escuro"]
        salvar_config(self.config)
        self.aplicar_tema()
        self.criar_botoes()
        
        # Atualizar título também
        for widget in self.janela.winfo_children():
            if isinstance(widget, tk.Label):
                if "ADRENALINE" in widget.cget("text"):
                    widget.configure(bg=self.cor_fundo)
                elif "PDV Auto" in widget.cget("text"):
                    widget.configure(bg=self.cor_fundo, fg=self.cor_texto)
    
    def sair(self):
        if messagebox.askyesno("Sair", "Deseja realmente sair do Adrenaline PDV?"):
            self.banco.fechar()
            self.janela.destroy()
    
    def executar(self):
        self.janela.mainloop()

if __name__ == "__main__":
    app = AdrenalinePDV()
    app.executar()