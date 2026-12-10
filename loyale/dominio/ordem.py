"""Ordem concreta e exemplo independente para Duck Typing."""
from datetime import datetime
from .itens import ItemOrdem


class Ordem:
    def __init__(self, id: int, cliente, itens: list[ItemOrdem], data=None):
        self.id = id
        self.cliente = cliente
        self.itens = itens
        self.data = data or datetime.now()
        self.total = 0.0

    def calcularTotal(self) -> float:
        self.total = sum(item.calcularSubtotal() for item in self.itens)
        return self.total

    def obterDetalhes(self) -> str:
        return (
            f"Ordem {self.id} | {self.cliente.nome} | "
            f"{self.calcularTotal():.2f} EUR"
        )


class OrdemEspecial:
    """Não herda de Ordem; cumpre o protocolo informal calcularTotal()."""

    def __init__(self, total: float):
        self.total = total

    def calcularTotal(self) -> float:
        return self.total
