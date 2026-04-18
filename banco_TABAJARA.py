

from Cliente import Cliente
import pandas as pd
from criar_conta import criar_conta
from adicionar_conta import adicionar_conta
from acessar_conta import Acessar_conta
import os
#   arquivo.py      nome da nossa classe




caminho_excel = "Cliente_banco_tabajara.xlsx"




# Regras para cada opção no menu
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("SEJA BEM VINDO")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

print("")#separar linha 



#opçao para o usuario
print("Senhor(A)""Escolha uma das opções abaixo:")


print("1 - criar conta com dados bancarios  ")
print("--------------------------") 
print("2 - Acessar conta ")
print("--------------------------") 
print("3 - Saque, Deposito, saldo")



dados_bancarios = int(input("Digite um numero  (1 / 2 / 3):"))



if dados_bancarios == 1:  #Solicitar dados do usuario
    
    print()#separar linha 
    print("--------------------------") 
    print("Opção 1 SELECIONADA")
    print("--------------------------") 
    print()#separar linha 
    
    print(" Digite os seus dados bancarios")

    nome_bancario = str(input("Nome: "))
    cpf = str(input("CPF:"))
    tipo_conta = (input("CONTA (Corrente, Salario, Poupança):"))
    
    
    df = pd.DataFrame()
    
    
    if os.path.exists(caminho_excel): #true
        print("Caminho arquivo ja existe :>")
        df = pd.read_excel(caminho_excel)


        adicionar = adicionar_conta(nome_bancario, cpf, tipo_conta)
        # chamando a funcao que esta dentro da classe Adicionar_conta
        novo_dado = adicionar.adicionar(df)
        
        
    else: 
        print("Arquivo não existe :<") #false
        
    
        
        #instancio para manipular os dados a dicionados pelo cliente
        conta = criar_conta(nome_bancario, cpf, tipo_conta)
        
        #identifico o caminho do excel e chamo a função salvar_excel
        novo_dado = conta.salvar_excel(caminho_excel)


    #ensirir nova linha no excel com dados digitados
    df = pd.concat([df, novo_dado], ignore_index=True)
        
    df.to_excel(caminho_excel, index=False)
    
    print(novo_dado)


elif dados_bancarios == 2:
    print("Opção 2 SELECIONADA")  
    #validar se o CPF informado e o numero conta
    
    cpf = str(input("CPF: "))
    numero_conta = int(input("Digite seu numero conta: "))
    
    acesso = Acessar_conta(cpf, numero_conta)
    resultado = acesso.validar_banco(caminho_excel)
    
    if resultado == True:
        print("--------------------")
        print("Escolha as opções")
        print("1 - saque")
        print("2 - deposito")
        print("3 - saldo")
        print("--------------------")
    
    #crie uma classe para saque com suas regras e validações
    #crie uma classe para deposito com suas regras e validações
    #crie uma classe para saldo com suas regras e validações
    
    
    
    
