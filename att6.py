#6. Escreva a classe Usuario e adicione as propriedades e o método (em Python):

class Usuario:
    def __init__(self, primeiro_nome, sobrenome):
        self.primeiro_nome = primeiro_nome
        self.sobrenome = sobrenome
    def retorna_ola(self):
        return f"Olá, {self.primeiro_nome} {self.sobrenome}!"