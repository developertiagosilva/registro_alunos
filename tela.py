# importando dependencias do Tkinter
from tkinter.ttk import *
from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog as fd

# importando pillow
from PIL import ImageTk, Image

# tk calendar
from tkcalendar import Calendar, DateEntry
from datetime import date

# Importando main
from main import *

# cores
co0 = "#2e2d2b"  # Preta
co1 = "#feffff"  # Branca   
co2 = "#e5e5e5"  # grey
co3 = "#00a095"  # Verde
co4 = "#403d3d"   # letra
co6 = "#003452"   # azul
co7 = "#ef5350"   # vermelha

co6 = "#146C94"   # azul
co8 = "#263238"   # + verde
co9 = "#e9edf5"   # + verde

janela = Tk()
janela.title("")
janela.geometry('810x535')
janela.configure(background=co1)
janela.resizable(width=FALSE, height=FALSE)


style = Style(janela)
style.theme_use("clam")

#CRIANDO FRAME
frame_logo = Frame(janela, width=850, height=52, bg=co6)
frame_logo.grid(row=0, column=0, pady=0, padx=0, sticky=NSEW, columnspan=5)

frame_botoes = Frame(janela, width=100, height=200, bg=co1, relief=RAISED)
frame_botoes.grid(row=1, column=0, pady=1, padx=1, sticky=NSEW)

frame_detalhes = Frame(janela, width=800, height=100, bg=co1, relief=SOLID)
frame_detalhes.grid(row=1, column=1, pady=1, padx=10, sticky=NSEW)

frame_tabela = Frame(janela, width=800, height=100, bg=co1, relief=SOLID)
frame_tabela.grid(row=3, column=0, pady=0, padx=10, sticky=NSEW, columnspan=5)



#TRABALHANDO NO FRAME LOGO

global imagem, imagem_string, l_imagem
app_lg = Image.open('logo.png')
app_lg = app_lg.resize((55,55))
app_lg = ImageTk.PhotoImage(app_lg)
app_logo = Label(frame_logo, image=app_lg, text="  Sistema de Registro de Alunos", width=850, compound=LEFT, anchor=NW, font=('Verdana 15'), bg=co7, fg=co1)
app_logo.place(x=-2,y=-6)



#CRIANDO A FUNÇÃO PARA CADASTRO NA INTERFACE
# Função Adicionar
def adicionar():
    global imagem, imagem_string, l_imagem

    nome = e_nome.get()
    email = e_mail.get()
    tel = e_telefone.get()
    sexo = c_sexo.get()
    data = data_nascimento.get()
    endereco = e_endereco.get()
    curso = c_curso.get()
    img = imagem_string

    lista = [nome, email, tel, sexo, data, endereco, curso, img]

    # verificando se a lista contem valor vazio

    for i in lista:
        if i=='':
            messagebox.showerror('Erro', 'Preencha todos os campo')
            return
    # registrando os valoers

    sistema_de_registro.register_student(lista)

    # Limpando os campo de entrada 

    e_nome.delete(0,END)
    e_mail.delete(0,END)
    e_telefone.delete(0,END)
    c_sexo.delete(0,END)
    data_nascimento.delete(0,END)
    e_endereco.delete(0,END)
    c_curso.delete(0,END)

    # MOSTRANDO OS VALORES NA TABELA
    mostrar_alunos()

    #FUNÇÃO PROCURAR
def procurar():
    global imagem, imagem_string, l_imagem

    #obtendo o ID
    id_aluno = int(e_procurar.get())

    #procurar aluno, chamando a função

    dados = sistema_de_registro.search_student(id_aluno)

    e_nome.delete(0,END)
    e_mail.delete(0,END)
    e_telefone.delete(0,END)
    c_sexo.delete(0,END)
    data_nascimento.delete(0,END)
    e_endereco.delete(0,END)
    c_curso.delete(0,END)
# inserir valores nos campo de entradas
# 
    e_nome.insert(END,dados[1])
    e_mail.insert(END,dados[2])
    e_telefone.insert(END,dados[3])
    c_sexo.insert(END,dados[4])
    data_nascimento.insert(END,dados[5])
    e_endereco.insert(END,dados[6])
    c_curso.insert(END,dados[7])

    imagem = dados[8]
    imagem_string = imagem

    imagem = Image.open(imagem)
    imagem = imagem.resize((120,130))
    imagem = ImageTk.PhotoImage(imagem)

    l_imagem = Label(frame_detalhes, image=imagem, bg=co1, fg=co4)
    l_imagem.place(x=390, y=10)

#----------------------------------------------------------------------
#FUNÇÃO ATUALIZAR

def atualizar():
    global imagem, imagem_string, l_imagem

    #obtendo ID
    id_aluno = int(e_procurar.get())

    #obtendo os valores
    nome = e_nome.get()
    email = e_mail.get()
    tel = e_telefone.get()
    sexo = c_sexo.get()
    data = data_nascimento.get()
    endereco = e_endereco.get()
    curso = c_curso.get()
    img = imagem_string

    lista = [nome, email, tel, sexo, data, endereco, curso, img, id_aluno]

    # verificando se a lista contem valor vazio

    for i in lista:
        if i=='':
            messagebox.showerror('Erro', 'Preencha todos os campo')
            return
    # registrando os valoers

    sistema_de_registro.update_studante(lista)

    # Limpando os campo de entrada 

    e_nome.delete(0,END)
    e_mail.delete(0,END)
    e_telefone.delete(0,END)
    c_sexo.delete(0,END)
    data_nascimento.delete(0,END)
    e_endereco.delete(0,END)
    c_curso.delete(0,END)

#abrindo a imagem
    imagem = Image.open('logo.png')
    imagem = imagem.resize((120,130))
    imagem = ImageTk.PhotoImage(imagem)

    l_imagem = Label(frame_detalhes, image=imagem, bg=co1, fg=co4)
    l_imagem.place(x=390, y=10)

    # MOSTRANDO OS VALORES NA TABELA
    mostrar_alunos()



#----------------------------------------------------------------------

#======================================================================

def deletar():
    global imagem, imagem_string, l_imagem

    #obtendo ID
    id_aluno = int(e_procurar.get())

    #deletando o aluno
    sistema_de_registro.delete_student(id_aluno)

    # Limpando os campo de entrada 
    e_nome.delete(0,END)
    e_mail.delete(0,END)
    e_telefone.delete(0,END)
    c_sexo.delete(0,END)
    data_nascimento.delete(0,END)
    e_endereco.delete(0,END)
    c_curso.delete(0,END)

    e_procurar.delete(0,END)

    #abrindo a imagem   
    imagem = Image.open('logo.png')
    imagem = imagem.resize((120,130))
    imagem = ImageTk.PhotoImage(imagem)

    l_imagem = Label(frame_detalhes, image=imagem, bg=co1, fg=co4)
    l_imagem.place(x=390, y=10)

    # MOSTRANDO OS VALORES NA TABELA
    mostrar_alunos()


#======================================================================


#IMAGEM DO LADO DIREITO DO APP

imagem = Image.open('logo.png')
imagem = imagem.resize((120,130))
imagem = ImageTk.PhotoImage(imagem)
l_imagem = Label(frame_detalhes, image=imagem, bg=co1, fg=co4)
l_imagem.place(x=390, y=10)





#CRIANDO OS CAMPOS DE ENTRADA

l_nome = Label(frame_detalhes, text="Nome *", anchor=NW, font=('Yvy 10'), bg=co1, fg=co4)
l_nome.place(x=4, y=10)
e_nome = Entry(frame_detalhes, width=30, justify='left', relief='solid')
e_nome.place(x=7, y=40)

l_mail = Label(frame_detalhes, text="E-mail *", anchor=NW, font=('Yvy 10'), bg=co1, fg=co4)
l_mail.place(x=4, y=70)
e_mail = Entry(frame_detalhes, width=30, justify='left', relief='solid')
e_mail.place(x=7, y=100)

l_telefone = Label(frame_detalhes, text="Telefone *", anchor=NW, font=('Yvy 10'), bg=co1, fg=co4)
l_telefone.place(x=4, y=130)
e_telefone = Entry(frame_detalhes, width=15, justify='left', relief='solid')
e_telefone.place(x=7, y=160)

l_sexo = Label(frame_detalhes, text="Sexo *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_sexo.place(x=127, y=130)
c_sexo = ttk.Combobox(frame_detalhes, width=7, font=('Ivy 8 bold'), justify='center')
c_sexo['values'] = ('M','F', 'T')
c_sexo.place(x=130,y=160)

l_data_nascimento = Label(frame_detalhes, text="Data de Nascimento *", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_data_nascimento.place(x=220, y=10)
data_nascimento = DateEntry(frame_detalhes, Width=18, justify='center', background='darkblue', foreground='white', borderwidth=2, year=2026)
data_nascimento.place(x=224, y=40)


l_endereco = Label(frame_detalhes, text="Endereço *", anchor=NW, font=('Yvy 10'), bg=co1, fg=co4)
l_endereco.place(x=220, y=70)
e_endereco = Entry(frame_detalhes, width=20, justify='left', relief='solid')
e_endereco.place(x=224, y=100)


cursos = ['Informatica', 'Engenharia', 'Medicina']
l_curso = Label(frame_detalhes, text="Curso *", anchor=NW, font=('Yvy 10'), bg=co1, fg=co4)
l_curso.place(x=220, y=130)
c_curso = ttk.Combobox(frame_detalhes, width=20, font=('Yvi 8 bold'), justify='center')
c_curso['values'] = (cursos)
c_curso.place(x=224, y=160)



#ESCOLHER IMAGEM
#from tkinter import filedialog as fd   ESTA E A BIBLIOTECA PARA UPDATE DA IMAGEM

def escolher_imagem():
    global imagem, imagem_string, l_imagem

    
    imagem = fd.askopenfilename()
    imagem_string=imagem

    imagem = Image.open(imagem)
    imagem = imagem.resize((120,130))
    imagem = ImageTk.PhotoImage(imagem)
    l_imagem = Label(frame_detalhes, image=imagem, bg=co1, fg=co4)
    l_imagem.place(x=390, y=10)

    botao_carregar['text'] = 'Trocar de foto'

botao_carregar = Button(frame_detalhes, command=escolher_imagem, text='Carregar Foto'.upper(), width=20, compound=CENTER, anchor=CENTER, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co1, fg=co0)
botao_carregar.place(x=390, y=160)


#TABELA ALUNOS
def mostrar_alunos():
    list_header = ['id','Nome', 'email', 'Telefone', 'sexo', 'Data', 'Endereço', 'Curso']

    df_list = sistema_de_registro.view_all_students()

    tree_aluno = ttk.Treeview(frame_tabela, selectmode="extended", columns=list_header, show="headings")

    #verdtical scrollbar
    vsb = ttk.Scrollbar(frame_tabela, orient="vertical", command=tree_aluno.yview)
    #horizontal scrollbar
    hsb = ttk.Scrollbar(frame_tabela, orient="horizontal", command=tree_aluno.xview)

    tree_aluno.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
    tree_aluno.grid(column=0, row=1, sticky='nsew')
    vsb.grid(column=1, row=1, sticky='ns')
    hsb.grid(column=0,row=2, sticky='ew')
    frame_tabela.grid_rowconfigure(0, weight=12)

    hd=["nw","nw","nw","center","center","center","center","center","center"]
    h=[40,150,150,70,70,70,120,100,100]
    n=0

    for col in list_header:
        tree_aluno.heading(col,text=col.title(), anchor=NW)
        #adjust the column's width to the header string
        tree_aluno.column(col, width=h[n],anchor=hd[n])

        n+=1
    for item in df_list:
        tree_aluno.insert('', 'end', values=item)




# PRODURAR ALUNO

frame_procurar = Frame(frame_botoes, width=40, height=55, bg=co1, relief=RAISED)
frame_procurar.grid(row=0, column=0, pady=10, padx=10, sticky=NSEW)


l_nome = Label(frame_procurar, text="Procurar Aluno [Entra ID]", anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
l_nome.grid(row=0, column=0, pady=10, padx=0, sticky=NSEW)
e_procurar = Entry(frame_procurar, width=5, justify='center', relief='solid', font=('Ivy 10'))
e_procurar.grid(row=1, column=0, pady=10, padx=0, sticky=NSEW)

botao_procurar = Button(frame_procurar, text='Produrar', command=procurar,  width=9, anchor=CENTER, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co1, fg=co0)
botao_procurar.grid(row=1, column=1, pady=10, padx=0, sticky=NSEW)

#BOTOES --------------------------------------------


app_img_adicionar = Image.open('adicionar.png')
app_img_adicionar = app_img_adicionar.resize((25,25))
app_img_adicionar = ImageTk.PhotoImage(app_img_adicionar)
app_adicionar = Button(frame_botoes, command=adicionar, image=app_img_adicionar, relief=GROOVE, text=' Adicionar', width=200, compound=LEFT, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)
app_adicionar.grid(row=1, column=0, pady=5, padx=10, sticky=NSEW)






app_img_atualizar = Image.open('update.png')
app_img_atualizar = app_img_atualizar.resize((25,25))
app_img_atualizar = ImageTk.PhotoImage(app_img_atualizar)
app_atualizar = Button(frame_botoes, command=atualizar, image=app_img_atualizar, relief=GROOVE, text=' atualizar', width=200, compound=LEFT, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)
app_atualizar.grid(row=2, column=0, pady=5, padx=10, sticky=NSEW)





app_img_deletar = Image.open('delete.png')
app_img_deletar = app_img_deletar.resize((25,25))
app_img_deletar = ImageTk.PhotoImage(app_img_deletar)
app_deletar = Button(frame_botoes, command=deletar,  image=app_img_deletar, relief=GROOVE, text=' Deletar', width=200, compound=LEFT, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)
app_deletar.grid(row=3, column=0, pady=5, padx=10, stick=NSEW)



#linha vertical
l_linha = Label(frame_botoes, relief=GROOVE, text=' h', width=1, height=123, anchor=NW, font=('Ivy 1'), bg=co1, fg=co0)
l_linha.place(x=234, y=15,)

#Outro exemplo de linha
# linha_vertical = ttk.Separator(frame_botoes,orient='vertical')
# linha_vertical.place(x=233, y=10, height=300)

# PAREI NO VIDEO EM
# 2:18


#chamar tabela 
mostrar_alunos()

janela.mainloop()


# 106:18 do video 
