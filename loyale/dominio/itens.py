"""Itens que compõem ordens e recompensas."""
from dataclasses import dataclass
from .produto import Produto


@dataclass(frozen=True)
class ItemOrdem:
    quantidade: int
    precoUnitario: float
    produto: Produto

    def calcularSubtotal(self) -> float:
        return self.quantidade * self.precoUnitario


@dataclass(frozen=True)
class ItemRecompensa:
    quantidade: int
    produto: Produto

    def obterTotalPecas(self) -> int:
        return self.quantidade * self.produto.quantidadePecas
