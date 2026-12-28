<h1 align="center">Cómo verificar precios y disponibilidad de variantes de Shopify con Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

La camiseta figura como disponible y el precio mínimo es correcto. ¿Se puede comprar la azul en talla S? ¿Cuánto cuesta la blanca en M? Compara el plan de lanzamiento con una copia de los datos de la tienda antes de editar el producto.

Los datos son ficticios. El análisis es local. Para probar un CAPTCHA por separado en un sistema propio, consulta [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme).

## Inicio rápido

Ejecuta los comandos desde la raíz con Python 3.12. No necesitas paquetes ni claves. El primero muestra el CSV y el segundo guarda el JSON.

```sh
python3 src/check.py examples/plan.csv examples/product.json
python3 src/check.py examples/plan.csv examples/product.json --format json > comparison.json
```

[plan.csv](../../examples/plan.csv) + [product.json](../../examples/product.json) → [report.csv](../../examples/report.csv) · [report.json](../../examples/report.json)

## Cómo leer las seis filas

```csv
variant_id,plan_price,site_price,plan_available,site_available,result
101,2500,2500,true,true,match
102,2500,2900,true,true,price_diff
103,2800,2800,true,false,available_diff
104,2800,,false,,not_in_snapshot
105,,3000,,true,unplanned
106,3000,3000,true,,unknown_available
```

La variante 102 cuesta 2900 en lugar de 2500. El precio de la 103 coincide, pero no está disponible. Falta el dato de disponibilidad de la 106: no la marques como agotada.

Solo la 101 coincide en ambos campos. La 104 no aparece en la copia y la 105 no estaba prevista. Comprueba que la copia esté completa. El informe no confirma eliminaciones ni mide existencias.

## Con tus propios datos

```csv
product_id,variant_id,price,available
880,101,2500,true
```

Respeta el encabezado del CSV de ejemplo. Es una plantilla propia, no un archivo de importación de Shopify. Incluye un solo producto y no repitas variantes. Usa identificadores enteros positivos sin ceros iniciales, precios enteros no negativos y true o false.

Usa una respuesta guardada de [Shopify Ajax Product API](https://shopify.dev/docs/api/ajax/reference/product). Verifica el mercado, la moneda, la unidad original del precio y el período. Tras validar el producto, el programa cruza los ID de variante sin depender del orden, los nombres o los SKU. No convierte divisas.

Una barra vertical separa las diferencias simultáneas. Un dato desconocido queda vacío en CSV y como null en JSON. Importa los ID como texto. Un ID duplicado, un producto distinto o un formato inválido detienen el proceso con código 2. Un informe válido devuelve 0 aunque haya diferencias.

## Pruebas

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Python CLI](../../src/check.py) · [Engineering review](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

Usa solo datos propios o autorizados. No subas datos de clientes, cookies ni originales a Git. Si se exige verificación, detente y avisa al propietario. La tienda no se modifica.

## Conclusion

Revisa el precio de la 102 y la disponibilidad de la 106. El programa no envía datos a [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Shopify.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
