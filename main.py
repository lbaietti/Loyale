"""Ponto de entrada demonstrativo do Loyale modularizado."""
from datetime import datetime
from loyale.dominio import (
    Cliente, Produto, TipoProduto, ItemOrdem, ItemRecompensa,
    RecompensaSimples, RecompensaCombinada, Ordem,
)
from loyale.servicos.processamento_compra import processarCompra
from loyale.polimorfismo.implementacao import (
    FaturacaoAtual, FaturacaoExterna, ProcessadorCompra,
)


def main():
    cliente = Cliente(1, "Ana", "ana@email.pt", "912345678")
    produto = Produto(10, "Fusion", TipoProduto.FUSION, 16, 8.0)
    ordem = Ordem(1, cliente, [ItemOrdem(4, 30.0, produto)], datetime.now())

    cartao = processarCompra(cliente, ordem)
    print("Cartão:", cartao.obterEstado() if cartao else "Ainda não criado")

    recompensas = [
        RecompensaSimples(
            1, "Caixa", "Recompensa simples",
            Produto(11, "Salmon Sky", TipoProduto.SALMON_SKY, 32, 12.0),
        ),
        RecompensaCombinada(
            2, "Duas variedades", "Recompensa combinada",
            [ItemRecompensa(1, produto), ItemRecompensa(1, produto)],
        ),
    ]
    for recompensa in recompensas:
        print(recompensa.obterDescricao(), recompensa.calcularTotalPecas())

    print("Pagamento local:", ProcessadorCompra(FaturacaoAtual()).processarCompra(ordem))
    print("Pagamento externo:", ProcessadorCompra(FaturacaoExterna()).processarCompra(ordem))


if __name__ == "__main__":
    main()
