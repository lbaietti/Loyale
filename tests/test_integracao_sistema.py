"""Integração do fluxo de compra, cartão e resgate de recompensa."""
import unittest
from datetime import date, timedelta
from loyale.dominio import (
    Cliente, Produto, TipoProduto, ItemOrdem, Ordem,
    RecompensaSimples, CartaoFidelizacao,
)
from loyale.servicos.processamento_compra import processarCompra


class TestesIntegracaoSistema(unittest.TestCase):
    def test_compra_quando_acumula_dez_carimbos_entao_permite_resgate(self):
        cliente = Cliente(1, "Ana", "ana@email.pt", "912345678")
        produto_compra = Produto(1, "Menu", TipoProduto.FUSION, 1, 30.0)
        data_inicio = date.today()
        cartao = None

        for numero in range(1, 11):
            ordem = Ordem(
                numero, cliente,
                [ItemOrdem(1, 30.0, produto_compra)],
                data_inicio,
            )
            cartao = processarCompra(cliente, ordem)

        self.assertEqual(len(cliente.ordens), 10, "Todas as compras devem ficar associadas ao cliente.")
        self.assertEqual(cartao.carimbos, 10, "Dez compras elegíveis devem acumular dez carimbos.")
        self.assertTrue(cartao.recompensaDisponivel, "O cartão completo deve disponibilizar a recompensa.")

        produto_recompensa = Produto(2, "Salmon Sky", TipoProduto.SALMON_SKY, 32, 12.0)
        recompensa = RecompensaSimples(1, "Caixa", "Recompensa", produto_recompensa)
        cartao.resgatarRecompensa(recompensa)
        self.assertEqual(cartao.obterEstado(), "Recompensa resgatada")
        self.assertFalse(cartao.recompensaDisponivel)


if __name__ == "__main__":
    unittest.main()
