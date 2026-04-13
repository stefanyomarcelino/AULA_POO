from Cliente import Cliente
import pandas as pd

#init = criar moldes dos dados que queremos trabalhar com aquela classe

class criar_conta: #criar classe (quando for importar precisa estar com esse nome )
    def __init__(self, nome_bancario, cpf, tipo_conta): #funções em herar
        #atributos
        self.nome_bancario = nome_bancario  
        self.cpf = cpf                      
        self.tipo_conta = tipo_conta       
        self.numero_conta = 0
        self.agencia = 400
        self.extrato_bancario = 0

        #Instancio cliente
        self.cliente = Cliente(self.nome_bancario, self.cpf, self.tipo_conta, self.numero_conta, self.agencia, self.extrato_bancario)

    def salvar_excel(self, caminho_excel):
        dados = {
            "nome_bancario": [self.nome_bancario],
            "cpf": [self.cpf],
            "tipo_conta": [self.tipo_conta],
            "numero_conta": [self.numero_conta],
            "agencia": [self.agencia],
            "extrato_bancario": [self.extrato_bancario],
        }

        excel = pd.DataFrame(dados)
        #to_excel = salvar e criar dados
        return excel
        