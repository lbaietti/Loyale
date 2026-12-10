"""Testes unitários do protocolo informal de Duck Typing."""
import unittest
from loyale.dominio import Ordem, OrdemEspecial, Cliente, Produto, TipoProduto, ItemOrdem


class TestesUnitariosDuckTyping(unittest.TestCase):
    def setUp(self):
        self.cliente = Cliente(1, "Ana", "ana@email.pt", "912345678")
        self.produto = Produto(1, "Fusion", TipoProduto.FUSION, 16, 8.0)

    def test_ordem_quando_calcula_total_entao_soma_subtotais(self):
        ordem = Ordem(1, self.cliente, [ItemOrdem(2, 30.0, self.produto)])
        self.assertEqual(
            ordem.calcularTotal(), 60.0,
            "O total da ordem deve corresponder à soma dos subtotais.",
        )

    def test_ordem_especial_quando_calcula_total_entao_devolve_valor_configurado(self):
        ordem = OrdemEspecial(75.5)
        self.assertEqual(
            ordem.calcularTotal(), 75.5,
            "A ordem especial deve disponibilizar calcularTotal sem herdar de Ordem.",
        )

    def test_ordens_quando_verifica_protocolo_entao_nao_exigem_heranca_comum(self):
        normal = Ordem(1, self.cliente, [ItemOrdem(1, 40.0, self.produto)])
        especial = OrdemEspecial(55.0)
        for objeto in (normal, especial):
            self.assertTrue(
                callable(getattr(objeto, "calcularTotal", None)),
                "Cada objeto aceite pelo processamento deve disponibilizar calcularTotal().",
            )
        self.assertFalse(
            isinstance(especial, Ordem),
            "OrdemEspecial deve permanecer independente para demonstrar Duck Typing.",
        )


if __name__ == "__main__":
    unittest.main()
