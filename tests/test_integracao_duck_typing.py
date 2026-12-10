"""Integração: ordens de tipos diferentes no mesmo processamento."""
import unittest
from loyale.dominio import Ordem, OrdemEspecial, Cliente, Produto, TipoProduto, ItemOrdem
from loyale.polimorfismo.implementacao import FaturacaoAtual, ProcessadorCompra


class TestesIntegracaoDuckTyping(unittest.TestCase):
    def test_processador_quando_recebe_ordens_de_tipos_diferentes_entao_processa_ambas(self):
        cliente = Cliente(1, "Ana", "ana@email.pt", "912345678")
        produto = Produto(1, "Fusion", TipoProduto.FUSION, 16, 8.0)
        ordem_normal = Ordem(1, cliente, [ItemOrdem(2, 30.0, produto)])
        ordem_especial = OrdemEspecial(90.0)
        processador = ProcessadorCompra(FaturacaoAtual())

        resultados = [
            processador.processarCompra(ordem_normal),
            processador.processarCompra(ordem_especial),
        ]
        self.assertEqual(
            resultados, [True, True],
            "O mesmo processador deve aceitar ordens independentes que cumprem calcularTotal().",
        )


if __name__ == "__main__":
    unittest.main()
