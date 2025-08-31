import customtkinter as ctk

# criando a janela
janela = ctk.CTk()
janela.title("Interface Gráfica")
janela.geometry("600x380")

# criando a função do botão

#função que cadastra o filme
def cadastrar_filme():
    resposta.configure(text="Cadastrado com Sucesso!")

# inserindo componentes
titulo = ctk.CTkLabel(janela, text="Interface Gráfica", font=("Arial", 20, "bold"))
titulo.pack(pady=5)

filme = ctk.CTkLabel(janela, text="Filme :", font=("Arial", 16)) 
filme.pack(pady=5) 
filmetxt = ctk.CTkEntry(janela, placeholder_text="Digite o nome do filme")
filmetxt.pack(pady=5)

ano = ctk.CTkLabel(janela, text="Ano do Filme :", font=("Arial", 16)) 
ano.pack(pady=5) 
anotxt = ctk.CTkEntry(janela, placeholder_text="Digite o ano do filme")
anotxt.pack(pady=5)

generoquadro = ctk.CTkFrame(janela)
generoquadro.pack(pady=5)

generoacao = ctk.CTkCheckBox(generoquadro, text="Ação")
generoacao.pack(pady=5)

generosuspense = ctk.CTkCheckBox(generoquadro, text="Suspense")
generosuspense.pack(pady=5)

generopolicial = ctk.CTkCheckBox(generoquadro, text="Policial")
generopolicial.pack(pady=5)

botao = ctk.CTkButton(janela, text="Enviar", command=cadastrar_filme, state="disabled")
botao.pack(pady=5)

#função que só permite cadastrar caso as entradas de texto estejam preenchidas
def verificar_campos(*args):    
    if (filmetxt.get().strip() and anotxt.get().strip() and
        (generoacao.get() or generosuspense.get() or generopolicial.get())):
       botao.configure(state="normal")
    else:
       botao.configure(state="disabled")       
#outras maneira de fazer a função
''' 
forma 2
def verificar_campos(event=None):
    nome_preenchido = bool(filmetxt.get().strip())
    ano_preenchido = bool(anotxt.get().strip())
    genero_selecionado = generoacao.get() or generosuspense.get() or generopolicial.get()
    if nome_preenchido and ano_preenchido and genero_selecionado:
        botao.configure(state="normal")
    else:
        botao.configure(state="disabled")               
forma 3 
def verificar_campos(event=None):
    generos = [generoacao.get(), generosuspense.get(), generopolicial.get()]
    if filmetxt.get().strip() and anotxt.get().strip() and any(generos):
        botao.configure(state="normal")
    else:
        botao.configure(state="disabled")
'''

filmetxt.bind("<KeyRelease>", verificar_campos)
anotxt.bind("<KeyRelease>", verificar_campos)
generoacao.bind("<ButtonRelease-1>", verificar_campos)
generosuspense.bind("<ButtonRelease-1>", verificar_campos)
generopolicial.bind("<ButtonRelease-1>", verificar_campos)

resposta = ctk.CTkLabel(janela, text="", font=("Arial", 16))
resposta.pack(pady=5)
# executando a janela
janela.mainloop()