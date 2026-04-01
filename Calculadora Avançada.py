import tkinter as tk    # Biblioteca para criar a Interface
from tkinter import messagebox  # Importa oa caixa de diálogo para exibir erros
import math 
# Biblioteca de funções matemáricas
# math.sqrt(x) -> Raíz quadrada
# math.sin(x) -> Seno
# math.log10(x) -> Logarítimo

def clicar_botão(valor): # Função para adicionar números e operações na tela
    atual = entrada.get() # Pega o que já está escrito na tela
    entrada.delete(0, tk.END) # Apaga o conteúdo atual para atualizar
    entrada.insert(0, atual + str(valor)) # Insere o conteúdo antigo + o novo botão clicado

def limpar():   # Função para apagar tudo o que está na tela
    entrada.delete(0, tk.END) # Remove todo o texto da caixa de entrada

def calcular():
# Função que faz o calculo final
    try:
        expressao = entrada.get() # Pega a string matemática da tela
        expressao = expressao.replace('^', '**').replace('sin', 'math.sin').replace('cos', 'math.cos')
        # Substitui símbolos visuais por ccomandos que o Python entende

        resultado = eval(expressao) # A função eval() resolve a conta matemática
        entrada.delete(0, tk.END) # Limpa a tela
        entrada.insert(0, str(resultado)) # Exibe o resultado final
    except Exception:
        messagebox.showerror("Erro", "Expressão Inválida") # Se a conta estiver errada, avisa o usuário

# --- Configuração da Interface ---

root = tk.Tk() #Cria a janela do programa
root.title("calculadora Científica Python") # Define o título da janela
root.configure(bg="#214468") # Define a cor do fundo da janela (cinza escuro)

# Cria o campo de texto onde os números aparecem
entrada = tk.Entry(root, width=16, font=('Arial', 24), borderwidth=5, relief="flat", justify='right')
entrada.grid(row=0, column=0, columnspan=4, padx=10, pady=20)  # Posiciona na primeira linha, ocupando 4 colunas

# Lista de botões: Números, Operações e Funções Científicas
botões =[ 
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+',
    'sin', 'cos', '^', 'sqrt'
]

# Variáveis para controlar a posição (linha e coluna) dos botões na grade
row_val = 1
col_val = 0

# Loop para criar e posicionar cada botão automaticamente
for botao in botões:
    # A linha abaixo define o que acontece ao clicar (Lógica de decisão)
    action = lambda x=botao: clicar_botão(x) if x not in ['=', 'c'] else (calcular() if x == '=' else limpar())

    # Criar o objeto do botão com estilo e comando
    tk.Button(root, text=botao, width=5, height=2, font=('Arial', 14), bg="#ecf0f1",
              command=action).grid(row=row_val, column=col_val, sticky="nsew", padx=2, pady=2)

    col_val += 1 # Pula para a próxima coluna
    if col_val > 3: # Se chegar na quarta coluna, volta para a primeira e pula de linha
        col_val = 0
        row_val += 1

root.mainloop() # Mantém a janela aberta até o usuário fechar
