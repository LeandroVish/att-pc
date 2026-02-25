# 8. Defina os valores do primeiro e último nome para usuario1.

class Usuario:
    def __init__(self, primeiro_nome, sobrenome):
        self.primeiro_nome = primeiro_nome
        self.sobrenome = sobrenome
    def retorna_ola(self):
        return f"Olá, {self.primeiro_nome} {self.sobrenome}!"
    
usuario1 = Usuario("Leandro", "Gustavo")
usuario1.primeiro_nome = "Leandro"
usuario1.sobrenome = "Gustavo"