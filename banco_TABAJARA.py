

from Cliente import Cliente
import pandas as pd
from criar_conta import criar_conta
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
    cpf = float(input("CPF:"))
    tipo_conta = (input("CONTA (Corrente, Salario, Poupança):"))
    
    if os.path.exists(caminho_excel): #true
        print("Caminho arquivo existe :>")
        df = pd.read_excel(aminho_excel)
        
    else: 
        print("Arquivo não existe :<") #false
        
        df = pd.DataFrame()
        
        #instancio para manipular os dados a dicionados pelo cliente
        conta = criar_conta(nome_bancario, cpf, tipo_conta)
        
        #identifico o caminho do excel e chamo a função salvar_excel
        novo_dados = conta.salvar_excel(caminho_excel)
        
    df.to_excel(caminho_excel, index=False)
   
   
     
