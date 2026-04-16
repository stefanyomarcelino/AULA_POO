from Cliente import Cliente
import pandas as pd

#init = criar moldes dos dados que queremos trabalhar com aquela classe

class criar_conta: #criar classe (quando for importar precisa estar com esse nome ) #funções em herar
        #atributos
    def __init__(self, nome_bancario, cpf, tipo_conta):
        # self.nome_bancario = nome_bancario   # ← isso precisa estar aqui
        # self.cpf = cpf
        # self.tipo_conta = tipo_conta    
        # self.numero_conta = 0
        # self.agencia = 400
        # self.extrato_bancario = 0


        self.cliente = Cliente(nome_bancario, cpf, tipo_conta)

    def salvar_excel(self, caminho_excel):
        dados = self.cliente.dicionario_cliente()
        

        excel = pd.DataFrame(dados)
        #to_excel = salvar e criar dados
        return excel
        