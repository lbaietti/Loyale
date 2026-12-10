# Loyale — AF5.2 | Versão modular com testes

## Estrutura
- `loyale/dominio/`: Produto, itens, recompensas, cliente, cartão e ordens.
- `loyale/servicos/`: processamento da compra e atribuição de carimbos.
- `loyale/polimorfismo/`: ABC `GatewayFaturacao`, implementações e `ProcessadorCompra`.
- `tests/`: testes unitários e de integração.
- `main.py`: demonstração de utilização.

## Executar
Na raiz do projeto:
```bash
python main.py
python -m unittest discover -s tests -v
```

## Cobertura planeada
- ABC: contrato `Recompensa`, subclasses, regra de construção e contrato mínimo ISP do `GatewayFaturacao`.
- Duck Typing: cálculo de `Ordem`, cálculo de `OrdemEspecial` e independência de herança.
- Integração ABC: substituição de gateways e extensão de uma modalidade de recompensa.
- Integração Duck Typing: ordens independentes no mesmo `ProcessadorCompra`.
- Integração de domínio: compras, acumulação de carimbos e resgate.

A faturação atual/externa é simulada; não existe integração real com fornecedores.
