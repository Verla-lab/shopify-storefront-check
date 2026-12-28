<h1 align="center">Como conferir preços e disponibilidade de variantes da Shopify com Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

A camiseta aparece disponível pelo preço inicial previsto. Mas dá para comprar a azul no tamanho S? Quanto custa a branca M? Compare o plano de lançamento com uma cópia dos dados da loja antes de alterar o produto.

Os dados são fictícios e a análise é local. Para testes separados de CAPTCHA em sistemas próprios, consulte [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme).

## Início rápido

Na raiz do projeto, use Python 3.12. Não é preciso instalar pacotes nem usar chaves. O primeiro comando exibe o CSV e o segundo salva o JSON.

```sh
python3 src/check.py examples/plan.csv examples/product.json
python3 src/check.py examples/plan.csv examples/product.json --format json > comparison.json
```

[plan.csv](../../examples/plan.csv) + [product.json](../../examples/product.json) → [report.csv](../../examples/report.csv) · [report.json](../../examples/report.json)

## Como ler as seis linhas

```csv
variant_id,plan_price,site_price,plan_available,site_available,result
101,2500,2500,true,true,match
102,2500,2900,true,true,price_diff
103,2800,2800,true,false,available_diff
104,2800,,false,,not_in_snapshot
105,,3000,,true,unplanned
106,3000,3000,true,,unknown_available
```

A variante 102 custa 2900 em vez de 2500. A 103 tem o preço esperado, mas não está disponível para compra. A 106 não informa a disponibilidade. Isso não significa que esteja esgotada.

Só a 101 confere nos dois campos. A 104 não aparece na cópia e a 105 não consta no plano. Confira se a cópia está completa. O relatório não comprova exclusões nem informa quantidades em estoque.

## Use seus próprios dados

```csv
product_id,variant_id,price,available
880,101,2500,true
```

Mantenha o cabeçalho do CSV de exemplo. O modelo é do projeto, não de importação da Shopify. Inclua um produto por vez, sem repetir variantes. Use IDs inteiros positivos sem zeros à esquerda, preços inteiros não negativos e true ou false.

Use uma resposta salva da [Shopify Ajax Product API](https://shopify.dev/docs/api/ajax/reference/product). Confira mercado, moeda, unidade original do preço e período. O programa valida o produto e compara os IDs das variantes, sem depender da ordem, do título ou do SKU. Não há conversão de moeda.

Uma barra vertical separa divergências simultâneas. Valores desconhecidos ficam em branco no CSV e como null no JSON. Importe os IDs como texto. IDs duplicados, produtos diferentes ou formatos inválidos geram código 2. O relatório válido retorna 0 mesmo com divergências.

## Testes

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Python CLI](../../src/check.py) · [Engineering review](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

Use apenas dados próprios ou autorizados. Não envie dados de clientes, cookies nem originais ao Git. Se houver verificação, pare e chame o responsável pela loja. O programa não altera a loja.

## Conclusion

Confira o preço da 102 e a disponibilidade da 106. Nenhum dado é enviado ao [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Shopify.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
