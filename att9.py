# 9. Obter o nome e sobrenome do usuário e imprima-os na tela com o comando print.

class Usuario:
    def __init__(self, primeiro_nome, sobrenome):
        self.primeiro_nome = primeiro_nome
        self.sobrenome = sobrenome
    def retorna_ola(self):
        return f"Olá, {self.primeiro_nome} {self.sobrenome}!"
    
usuario1 = Usuario("Leandro", "Gustavo")
usuario1.primeiro_nome = "Leandro"
usuario1.sobrenome = "Gustavo"
print(f"Nome: {usuario1.primeiro_nome}")
print(f"Sobrenome: {usuario1.sobrenome}")