"""ABC de faturação, implementações e processamento polimórfico."""
from abc import ABC, abstractmethod


class GatewayFaturacao(ABC):
    """Contrato DIP entre o serviço de negócio e a faturação."""

    @abstractmethod
    def confirmarPagamento(self, ordem) -> bool:
        raise NotImplementedError


class FaturacaoAtual(GatewayFaturacao):
    def confirmarPagamento(self, ordem) -> bool:
        return ordem.calcularTotal() > 0


class FaturacaoExterna(GatewayFaturacao):
    def confirmarPagamento(self, ordem) -> bool:
        # Simulação: uma integração real comunicaria com a API do fornecedor.
        return ordem.calcularTotal() > 0


def processar_compra(ordem, gateway: GatewayFaturacao) -> bool:
    """Duck Typing na ordem e polimorfismo ABC no gateway."""
    total = ordem.calcularTotal()
    if total <= 0:
        return False
    return gateway.confirmarPagamento(ordem)


class ProcessadorCompra:
    """Serviço de alto nível com gateway recebido por injeção de dependência."""

    def __init__(self, gateway: GatewayFaturacao):
        self.gateway = gateway

    def processarCompra(self, ordem) -> bool:
        return processar_compra(ordem, self.gateway)
