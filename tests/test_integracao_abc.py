"""Integração: substituibilidade de gateways e extensão de recompensas."""
import unittest
from loyale.dominio import (
    Produto, TipoProduto, Recompensa, RecompensaSimples,
)
from loyale.polimorfismo.implementacao import (
    GatewayFaturacao, FaturacaoAtual, FaturacaoExterna, ProcessadorCompra,
)


class RecompensaEspecial(Recompensa):
    """Nova modalidade de teste: extensão sem alterar a ABC existente."""
    def calcularTotalPecas(self):
        return 32

    def obterDescricao(self):
        return f"{self.descricao}: modalidade especial"


class TestesIntegracaoABC(unittest.TestCase):
    def setUp(self):
        self.produto = Produto(1, "Salmon Sky", TipoProduto.SALMON_SKY, 32, 12.0)

    def test_processador_quando_gateway_e_substituido_entao_fluxo_permanece(self):
        ordem = type("OrdemDeTeste", (), {"calcularTotal": lambda self: 60.0})()
        resultados = []
        for gateway in (FaturacaoAtual(), FaturacaoExterna()):
            processador = ProcessadorCompra(gateway)
            resultados.append(processador.processarCompra(ordem))
        self.assertEqual(
            resultados, [True, True],
            "A troca da implementação de faturação não deve alterar o fluxo do serviço.",
        )

    def test_recompensa_quando_nova_subclasse_e_acrescentada_entao_contrato_permanece(self):
        recompensas = [
            RecompensaSimples(1, "Caixa", "Simples", self.produto),
            RecompensaEspecial(2, "Especial", "Nova"),
        ]
        for recompensa in recompensas:
            self.assertIsInstance(recompensa, Recompensa)
            self.assertEqual(
                recompensa.calcularTotalPecas(), 32,
                "A nova modalidade deve respeitar o contrato e a regra das 32 peças.",
            )
            self.assertTrue(recompensa.obterDescricao())


if __name__ == "__main__":
    unittest.main()
