<h1 align="center">How to Check Shopify Variant Prices and Availability with Python</h1>

[English](README.md) · [简体中文](docs/zh-CN/README.md) · [日本語](docs/ja/README.md) · [Español](docs/es/README.md) · [Português](docs/pt-BR/README.md) · [한국어](docs/ko/README.md)

## Introduction

Your Shopify product says it’s available and starts at 2500. But can someone buy the blue tee in size S, and does the white M still cost 2500? Compare your launch plan with a saved storefront response before changing the listing.

The files are synthetic. This offline check needs no shop access. For separate CAPTCHA testing on a system you own, see [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme).

## Quick start

Run from the project root with Python 3.12. No packages or keys needed. The first command prints CSV; the second saves JSON.

```sh
python3 src/check.py examples/plan.csv examples/product.json
python3 src/check.py examples/plan.csv examples/product.json --format json > comparison.json
```

[plan.csv](examples/plan.csv) + [product.json](examples/product.json) → [report.csv](examples/report.csv) · [report.json](examples/report.json)

## Read the six rows

```csv
variant_id,plan_price,site_price,plan_available,site_available,result
101,2500,2500,true,true,match
102,2500,2900,true,true,price_diff
103,2800,2800,true,false,available_diff
104,2800,,false,,not_in_snapshot
105,,3000,,true,unplanned
106,3000,3000,true,,unknown_available
```

Start with 102: the storefront shows 2900 instead of 2500. For 103, the price matches but the variant is unavailable. In contrast, 106 has no availability field. Don’t count it as sold out.

Only 101 matches both fields. The saved response lacks 104 and includes 105 outside the plan. Check whether the snapshot is complete before editing the listing. The report cannot establish a deletion or a stock count.

## Check your own product

```csv
product_id,variant_id,price,available
880,101,2500,true
```

Use the sample CSV header exactly as shown. This is a custom checklist, not a Shopify import file. Supply one product ID and unique variant IDs, positive integers without leading zeros. Record price as a nonnegative integer and availability as true or false.

Use a saved [Shopify Ajax Product API](https://shopify.dev/docs/api/ajax/reference/product) response. Match the market, currency, raw price units and time window yourself. The tool checks the product ID and joins variants by ID, not by position, title or SKU. It never converts currency.

If price and availability differ together, the result lists both with a vertical bar. Unknown values are blank in CSV and null in JSON. Import IDs as text in spreadsheets. Duplicate IDs, wrong products and malformed inputs stop with exit 2; a valid report exits 0 even with differences.

## Testing

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Python CLI](src/check.py) · [Engineering review](REVIEW.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

## Responsible Use

Use only your own or authorized product data. Keep customer records, cookies and originals out of Git. Stop for the owner if verification is required. The script never edits a store.

## Conclusion

Check the price for 102 and verify 106 before changing inventory. Nothing is sent to [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme).

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Shopify.

Developer sharing CapSolver integration examples.

## License

[MIT](LICENSE)
