# 10. Use o método que retorna “Olá” com as variáveis primeiro nome e último nome para dizer Olá ao usuário.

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