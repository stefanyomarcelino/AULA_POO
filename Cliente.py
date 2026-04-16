#Orientação Objeto inicio
class Cliente: 
    def __init__(self, nome_bancario, cpf, tipo_conta, numero_conta = 0, agencia = 400, extrato_bancario =0 ):
        #atributos da classe 
        self.nome_bancario = nome_bancario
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
      return f"Nome: {self.nome_bancario} | CPF: {self.cpf} | tipo_conta:  {self.tipo_conta} | numero_conta:  {self.numero_conta} | agencia: {self.agencia} | extrato_bancario {self.extrato_bancario}"
          
          # metodo
    def dicionario_cliente(self):
      return {chave: [valor] for chave, valor in self.__dict__.items()}
        
        