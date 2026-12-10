"""Coordenação da compra e atribuição de carimbos."""
from datetime import datetime
from ..dominio.cartao_fidelizacao import CartaoFidelizacao


def processarCompra(cliente, ordem):
    """Regista a ordem e atualiza ou cria o cartão elegível."""
    valor = ordem.calcularTotal()
    cliente.ordens.append(ordem)

    cartao = next(
        (
            atual for atual in reversed(cliente.cartoes)
            if not atual.estaCompleto() and atual.verificarValidade()
        ),
        None,
    )

    if valor < 30:
        return cartao

    if cartao is None:
        inicio = (
            ordem.data.date()
            if isinstance(ordem.data, datetime)
            else ordem.data
        )
        cartao = CartaoFidelizacao(len(cliente.cartoes) + 1, inicio)
        cliente.cartoes.append(cartao)

    cartao.adicionarCarimbo(valor)
    return cartao
