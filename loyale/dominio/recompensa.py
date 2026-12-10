"""ABC e modalidades concretas de recompensa."""
from abc import ABC, abstractmethod
from .itens import ItemRecompensa
from .produto import Produto


class Recompensa(ABC):
    """Contrato comum: calcular peças e produzir uma descrição."""

    def __init__(self, id: int, nome: str, descricao: str):
        self.id = id
        self.nome = nome
        self.descricao = descricao

    @abstractmethod
    def calcularTotalPecas(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def obterDescricao(self) -> str:
        raise NotImplementedError


class RecompensaSimples(Recompensa):
    def __init__(self, id: int, nome: str, descricao: str, produto: Produto):
        super().__init__(id, nome, descricao)
        self.produto = produto

    def calcularTotalPecas(self) -> int:
        return self.produto.quantidadePecas

    def obterDescricao(self) -> str:
        return f"{self.descricao}: {self.produto.nome}"


class RecompensaCombinada(Recompensa):
    def __init__(
        self, id: int, nome: str, descricao: str,
        itens: list[ItemRecompensa],
    ):
        super().__init__(id, nome, descricao)
        if len(itens) != 2:
            raise ValueError("A recompensa combinada exige exatamente 2 itens.")
        self.itens = itens

    def calcularTotalPecas(self) -> int:
        return sum(item.obterTotalPecas() for item in self.itens)

    def obterDescricao(self) -> str:
        nomes = " + ".join(item.produto.nome for item in self.itens)
        return f"{self.descricao}: {nomes}"
