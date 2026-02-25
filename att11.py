# 11. Crie (instancie) outro objeto. Chame-o de usuario2, dê a ele o primeiro nome de “Jane” e o sobrenome de “Silva”, e depois diga “Olá” ao usuário.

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
print(usuario1.retorna_ola())

usuario2 = Usuario("Jane", "Silva")
usuario2.primeiro_nome = "Jane"
usuario2.sobrenome = "Silva"
print(f"Nome: {usuario2.primeiro_nome}")
print(f"Sobrenome: {usuario2.sobrenome}")
print(usuario2.retorna_ola())