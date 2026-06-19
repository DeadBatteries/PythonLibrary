import sqlite3
from modules.validate_book import validate
from modules.create_table import create_table
from modules.createbook import create_book

#Sistema de Biblioteca em desenvolvimento com o objetivo de entender como funcionam, e como realizar consultas em bancos de dados

def library():

    print ("=" * 20)
    print("V-Library")
    print("=" *20)

    print("""
        
        Opções Disponíveis
        
        1-Cadastrar Livro
        
        !|UNDER CONSTRUCTION|!
          
        0-Sair
        
    """)

    optionselect = int(input("Digite: "))

    if optionselect == 1:

        print("="*20)
        print("CADASTRO")
        print("="*20)

        print("""

        1-Cadastrar Novo Livro
        0-Sair

              """)
        
        optionselect = int(input("Digite: "))

        if optionselect == 1:
            print("="*20)
            print("FICHA CADASTRAL")
            print("="*20)

            nome_input=input("Nome do Livro: ")
            autor_input=input("Autor: ")
            genero_input=input("Genêro: ")
            launchdate_input=int(input("Ano de lançamento"))
            storage_input=int(input("Quantidade: "))

            if validate(nome_input, autor_input, genero_input, launchdate_input, storage_input):

                print("Validação Concluída")

                create_book(nome_input, autor_input, genero_input, launchdate_input, storage_input)
                


        elif optionselect == 2:
            library()
    
    elif optionselect == 0:
        print("Progama encerrado")

library()