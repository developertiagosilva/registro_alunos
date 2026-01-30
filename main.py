#aula
#https://www.youtube.com/watch?v=SyvuZ0or1oI


import sqlite3
from tkinter import messagebox



class SistemaDeRegistro:
    def __init__(self):
        self.comn = sqlite3.connect('estudante.db')
        self.c = self.comn.cursor()
        self.create_table()

    def create_table(self):
        self.c.execute(''' CREATE TABLE IF NOT EXISTS estudantes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nome TEXT NOT NULL,
                    email TEXT NOT NULL,
                    tel TEXT NOT NULL,
                    sexo TEXT NOT NULL,
                    data_nascimento TEXT NOT NULL,
                    endereco TEXT NOT NULL,
                    curso TEXT NOT NULL,
                    picture TEXT NOT NULL) ''') 
        self.comn.commit()
    

    def register_student(self, estudantes):
        self.c.execute("INSERT INTO estudantes (nome, email, tel, sexo, data_nascimento, endereco, curso, picture) VALUES (?,?,?,?,?,?,?,?)",
                    (estudantes))
        self.comn.commit()

    # #MOSTRANDO MENSAGEM DE SUCESSO
    # messagebox.showinfo('Sucesso', 'Registro com sucesso!')

    def view_all_students(self):
        self.c.execute("SELECT * FROM estudantes")
        dados = self.c.fetchall()
        
        return dados
       
    def search_student(self, id):
        self.c.execute("SELECT * FROM estudantes WHERE id=?" , (id,))
        dados = self.c.fetchone()

        return dados

    def update_studante(self, nova_valores):
        query = "UPDATE estudantes SET nome=?, email=?, tel=?, sexo=?, data_nascimento=?, endereco=?, curso=?, picture=? WHERE id=?"
        self.c.execute(query, nova_valores)
        self.comn.commit()

        #MOSTRANDO MENSAGEM DE SUCESSO
        messagebox.showinfo('Sucesso', f'Estudante com ID:{nova_valores[8]} foi atualizado!')

    def delete_student(self, id):
        self.c.execute("DELETE FROM estudantes WHERE id = ?", (id,))

        self.comn.commit()

        #MOSTRANDO MENSAGEM DE SUCESSO
        messagebox.showinfo('Sucesso', f'Estudante com ID:{id} foi Deletado!')


#Criando um instancia do sistema de registro de estudantes SistemaDeRegistro
sistema_de_registro = SistemaDeRegistro()





# # inserindo informações NO BANCO DE DADOS SQLITE3
# estudante = ('Deniss', 'Deniss@gmail.com', '00000000', 'masculino', '01/01/1900', 'Asgard', 'viking', 'Foto200.png')
# sistema_de_registro.register_student(estudante)





# # VISUALIZAÇÃO DE TODOS OS DADOS DOS ESTUDANTES
# todos_estudantes = sistema_de_registro.view_all_students()



# PROCURAR ALUNO, ATRAVES DO SEARCH
# aluno = sistema_de_registro.search_student(1)


# #ATUALIZAR ALUNOS NOS REGISTROS
# estudante = ('AAAAA', 'AAAAA@gmail.com', 'AAAAA', 'AAAAA', '00/00/0000', 'AAAAA', 'AAAAA', 'AAAAA.png', 1)
# aluno = sistema_de_registro.update_studante(estudante)


# # #DELETAR UMA LINHA 
# sistema_de_registro.delete_student(2)


















# PROCURAR ALUNO
# ALUNO = SISTEMA_DE_REGISTRO_SEARCH_STUDE(3)


# Para instalar o tkcalendar use o comando: pip install tkcalendar
# Para instalar o Pillow usa o comando: pip install pillow

# importando dependencias do Tkinter
# from tkinter.ttk import *
# from tkinter import*
# from tkinter import ttk
# from tkinter import messagebox
# from tkinter import filedialog as fd

# importando pillow
# from PIL import ImageTk, Image

# tk calendar
# from tkcalendar import Calendar, DateEntry
# from datetime import date

# cores
# co0 = "#2e2d2b"  # Preta
# co1 = "#feffff"  # Branca   
# co2 = "#e5e5e5"  # grey
# co3 = "#00a095"  # Verde
# co4 = "#403d3d"   # letra
# co6 = "#003452"   # azul
# co7 = "#ef5350"   # vermelha

# co6 = "#146C94"   # azul
# co8 = "#263238"   # + verde
# co9 = "#e9edf5"   # + verde
