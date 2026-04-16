from Cliente import Cliente
import pandas as pd

class adicionar_conta:
    def __init__(self, nome_bancario, cpf, tipo_conta):
        
        # self.nome_bancario = nome_bancario
        # self.cpf = cpf
        # self.tipo_conta = tipo_conta

        # numero_conta = 0
        # agencia = 400
        # extrato_bancario = 0
        
        self.cliente = Cliente(nome_bancario, cpf, tipo_conta)

    
    
    def adicionar(self, caminho_excel):
        nova_linha = len(caminho_excel) # visão da NOVA LINHA CRIADA
        ultima_linha = caminho_excel.iloc[-1]
            
            
        dados = self.cliente.dicionario_cliente()
        
        dados["numero_conta"] = ultima_linha ["numero_conta"] +1
        dados["agencia"] = ultima_linha ["agencia"] +1
            
        novo_dado = pd.DataFrame(dados)
        return novo_dado
            
