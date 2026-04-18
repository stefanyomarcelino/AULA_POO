import pandas as pd
from Cliente import Cliente

class Acessar_conta:
    def __init__(self, cpf, numero_conta):
        
        self.cliente = Cliente(nome_bancario = "", cpf = cpf, tipo_conta = "", numero_conta = numero_conta, agencia=400, extrato_bancario=0)
        
    # metodo
    def validar_banco(self, caminho_excel):
        df = pd.read_excel(caminho_excel)
        
        cliente_encontrado = df [
            (df["cpf"].astype(str) == str(self.cliente.cpf)) &
            (df["numero_conta"].astype(str) == str(self.cliente.numero_conta))
        ]
        
    
        
        
        # se o cliente for encontrado, então mostrar a mensagem BEM VINDO e trazer os dados
        if not cliente_encontrado.empty:
            nome = cliente_encontrado.iloc[0]["nome_bancario"]
            print(f"Ola {nome} BEM-VINDO AO BANCO TABAJARA ")
            return True
        else:
            print("Cliente não encontrado, faça novamente")
            return False
            
