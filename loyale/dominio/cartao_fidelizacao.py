"""Regras de validade, acumulação de carimbos e resgate."""
from datetime import date
import calendar
from .recompensa import Recompensa


def adicionarValidade(dataInicio: date) -> date:
    """Acrescenta seis meses, ajustando o dia ao último dia do mês."""
    mes = dataInicio.month + 6
    ano = dataInicio.year + (mes - 1) // 12
    mes = (mes - 1) % 12 + 1
    dia = min(dataInicio.day, calendar.monthrange(ano, mes)[1])
    return date(ano, mes, dia)


class CartaoFidelizacao:
    def __init__(self, id: int, dataInicio: date | None = None):
        self.id = id
        self.dataInicio = dataInicio or date.today()
        self.dataValidade = adicionarValidade(self.dataInicio)
        self.carimbos = 0
        self.carimbosNecessarios = 10
        self.recompensaDisponivel = False
        self._recompensaResgatada = False
        self._recompensa = None

    def adicionarCarimbo(self, valorCompra: float) -> None:
        if valorCompra < 30 or not self.verificarValidade() or self.estaCompleto():
            return
        carimbos = int(valorCompra // 30)
        self.carimbos = min(self.carimbosNecessarios, self.carimbos + carimbos)
        if self.estaCompleto():
            self.recompensaDisponivel = True

    def estaCompleto(self) -> bool:
        return self.carimbos >= self.carimbosNecessarios

    def verificarValidade(self) -> bool:
        return date.today() <= self.dataValidade

    def resgatarRecompensa(self, recompensa: Recompensa) -> None:
        if (
            not self.verificarValidade()
            or not self.recompensaDisponivel
            or self._recompensaResgatada
        ):
            return
        if recompensa.calcularTotalPecas() != 32:
            raise ValueError("A recompensa tem de totalizar exatamente 32 peças.")
        self._recompensa = recompensa
        self._recompensaResgatada = True
        self.recompensaDisponivel = False

    def obterEstado(self) -> str:
        if not self.verificarValidade():
            return "Expirado"
        if self._recompensaResgatada:
            return "Recompensa resgatada"
        if self.estaCompleto():
            return "Completo - recompensa disponível"
        return f"Em curso: {self.carimbos}/{self.carimbosNecessarios}"
