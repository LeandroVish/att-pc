# 7. Crie a primeira instância e chame-a de usuario1.

class Usuario:
    def __init__(self, primeiro_nome, sobrenome):
        self.primeiro_nome = primeiro_nome
        self.sobrenome = sobrenome
    def retorna_ola(self):
        return f"Olá, {self.primeiro_nome} {self.sobrenome}!"
    
usuario1 = Usuario("Leandro", "Gustavo")