"""Produto e classificação dos produtos do programa de fidelização."""
from dataclasses import dataclass
from enum import Enum


class TipoProduto(Enum):
    FUSION = "FUSION"
    TRADICAO = "TRADICAO"
    ORIGINAL = "ORIGINAL"
    SALMON_SKY = "SALMON_SKY"
    SEA_FRESH = "SEA_FRESH"


@dataclass(frozen=True)
class Produto:
    id: int
    nome: str
    tipo: TipoProduto
    quantidadePecas: int
    preco: float

    def obterDetalhes(self) -> str:
        return f"{self.nome} ({self.tipo.value}) - {self.quantidadePecas} peças"

    def getPreco(self) -> float:
        return self.preco
