#Orientação Objeto inicio
class Cliente: 
    def __init__(self, nome_cliente, cpf, tipo_conta, numero_conta, agencia, extrato_bancario):
        #atributos da classe 
        self.nome_cliente = nome_cliente
        self.cpf = cpf
        self.tipo_conta = tipo_conta
        self.numero_conta = numero_conta
        self.agencia = agencia
        self.extrato_bancario = extrato_bancario
          #Evolução do dicionario
          #__int__ ele cria um molde dos dados do cliente, o objetivo é conseguir transferir dados por todos os arquivos py
          #self é o jeito que o Python usa para o objeto “se referir a ele mesmo”.
          
          
          #traduz para uma string (ai dá para mostrar ao usuario)
        def __str__(self):
            return f"Nome: {self.nome_cliente} | CPF: {self.cpf} | tipo_conta:  {self.tipo_conta} | numero_conta:  {self.numero_conta} | agencia: {self.agencia} | extrato_bancario {self.extrato_bancario}"
          
          
          
   
          
          
          