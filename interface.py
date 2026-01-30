# VIDEO DA INTERFACE
#https://www.youtube.com/watch?v=Px-DgrQ_wjI

# BIBLIOTECA

import customtkinter as ctk

#Configuração da aparencia
ctk.set_appearance_mode('dark')
# tem a opção de light, claro 

#Criação das fuções de funcionalidades
def validar_login():
    usuario = campo_usuario.get()
    senha = campo_senha.get()

#verificar se ao usuario é tiago e a senha 0001
    if usuario == 'tiago' and senha == '0001':
        resultado_login.configure(text='Login feito com secesso!', text_color='green')
    else:
        resultado_login.configure(text='Login Incorreto', text_color='red')

app = ctk.CTk()
app.title('Sistema de Login')
app.geometry('300x300')


# label - label e o nome do campos onde recebe a informação
# Entry - e o campo onde recebe a informação
# Button - e botão

# LABEL
label_usuario = ctk.CTkLabel(app, text='Usuário')
label_usuario.pack(pady=10)

# ENTRY
campo_usuario = ctk.CTkEntry(app,placeholder_text= 'Digite seu Usuário')
campo_usuario.pack(pady=10)



# LABEL
label_senha = ctk.CTkLabel(app, text='Senha')
label_senha.pack(pady=10)

campo_senha = ctk.CTkEntry(app,placeholder_text='Digite sua Senha')
# se colocar show='*' a senha e escondida por asterisco
# campo_senha = ctk.CTkEntry(app,placeholder_text='Digite sua Senha', show='*')
campo_senha.pack(pady=10)


botao_login = ctk.CTkButton(app,text='Login', command=validar_login)
botao_login.pack(pady=10)

#campo feedback do login
resultado_login = ctk.CTkLabel(app, text='')
resultado_login.pack(pady=10)


#Criação da Janela principal - 
#Criação dos campos

#Inicio o loop da aplicação
app.mainloop()