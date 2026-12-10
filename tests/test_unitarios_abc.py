"""Testes unitários da ABC Recompensa e do contrato GatewayFaturacao."""
import unittest
from abc import ABC

from loyale.dominio import (
    Produto, TipoProduto, ItemRecompensa,
    Recompensa, RecompensaSimples, RecompensaCombinada,
)
from loyale.polimorfismo.implementacao import (
    GatewayFaturacao, FaturacaoAtual, FaturacaoExterna,
)


class OrdemStub:
    def __init__(self, total):
        self.total = total

    def calcularTotal(self):
        return self.total


class TestesUnitariosABC(unittest.TestCase):
    def setUp(self):
        self.produto_32 = Produto(1, "Salmon Sky", TipoProduto.SALMON_SKY, 32, 12.0)
        self.produto_16 = Produto(2, "Fusion", TipoProduto.FUSION, 16, 8.0)

    def test_recompensa_simples_quando_calcula_pecas_entao_devolve_32(self):
        recompensa = RecompensaSimples(1, "Caixa", "Simples", self.produto_32)
        self.assertEqual(
            recompensa.calcularTotalPecas(), 32,
            "A recompensa simples deve devolver as 32 peças do produto.",
        )
        self.assertEqual(recompensa.obterDescricao(), "Simples: Salmon Sky")

    def test_recompensa_combinada_quando_recebe_itens_validos_entao_soma_pecas(self):
        itens = [ItemRecompensa(1, self.produto_16), ItemRecompensa(1, self.produto_16)]
        recompensa = RecompensaCombinada(2, "Duas variedades", "Combinada", itens)
        self.assertEqual(
            recompensa.calcularTotalPecas(), 32,
            "Dois itens de 16 peças devem totalizar 32 peças.",
        )
        self.assertIn("Fusion", recompensa.obterDescricao())
        with self.assertRaisesRegex(ValueError, "exatamente 2"):
            RecompensaCombinada(
                3, "Inválida", "Teste", [ItemRecompensa(1, self.produto_16)]
            )

    def test_gateway_quando_confirma_pagamento_entao_respeita_contrato_minimo_isp(self):
        self.assertTrue(issubclass(GatewayFaturacao, ABC))
        self.assertEqual(
            GatewayFaturacao.__abstractmethods__, frozenset({"confirmarPagamento"}),
            "GatewayFaturacao deve exigir apenas confirmarPagamento (ISP).",
        )
        for gateway in (FaturacaoAtual(), FaturacaoExterna()):
            self.assertTrue(
                gateway.confirmarPagamento(OrdemStub(25.0)),
                "Um pagamento de valor positivo deve ser confirmado.",
            )
            self.assertFalse(
                gateway.confirmarPagamento(OrdemStub(0.0)),
                "Um pagamento sem valor não deve ser confirmado.",
            )
        self.assertEqual(
            Recompensa.__abstractmethods__,
            frozenset({"calcularTotalPecas", "obterDescricao"}),
            "A ABC Recompensa deve expor apenas os dois comportamentos necessários.",
        )


if __name__ == "__main__":
    unittest.main()
