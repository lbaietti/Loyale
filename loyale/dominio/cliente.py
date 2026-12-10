"""Entidade Cliente e as suas associações."""
class Cliente:
    def __init__(self, id: int, nome: str, email: str, telefone: str):
        self.id = id
        self.nome = nome
        self.email = email
        self.telefone = telefone
        self.cartoes = []
        self.ordens = []

    def obterDados(self) -> str:
        return f"{self.nome} | {self.email} | {self.telefone}"
