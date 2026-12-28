<h1 align="center">Python で Shopify のバリエーション別の価格と販売可否を確認する</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Shopify の商品ページでは販売中で、最低価格も予定どおり。それでも青の S は買えるでしょうか。白の M の価格は？ 公開予定の一覧と保存済みの商品データを照合すると、確認すべきサイズがわかります。

架空のデータを使い、店舗には接続しません。自社環境で別途 CAPTCHA をテストする場合は [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme) を参照してください。

## 始め方

プロジェクト直下で Python 3.12 を使います。追加パッケージや鍵は不要です。最初のコマンドで CSV を表示し、次のコマンドで JSON を保存します。

```sh
python3 src/check.py examples/plan.csv examples/product.json
python3 src/check.py examples/plan.csv examples/product.json --format json > comparison.json
```

[plan.csv](../../examples/plan.csv) + [product.json](../../examples/product.json) → [report.csv](../../examples/report.csv) · [report.json](../../examples/report.json)

## 6 行の見方

```csv
variant_id,plan_price,site_price,plan_available,site_available,result
101,2500,2500,true,true,match
102,2500,2900,true,true,price_diff
103,2800,2800,true,false,available_diff
104,2800,,false,,not_in_snapshot
105,,3000,,true,unplanned
106,3000,3000,true,,unknown_available
```

102 は予定の 2500 に対し、店舗では 2900 です。103 は価格が一致しても購入できません。106 は販売可否の情報がなく、売り切れとは判断できません。

両項目が一致したのは 101 だけです。104 は保存データに、105 は予定表にありません。修正前にデータの完全性を確認してください。削除の有無や在庫数はわかりません。

## 自分の商品で試す

```csv
product_id,variant_id,price,available
880,101,2500,true
```

見本と同じ CSV ヘッダーを使います。Shopify のインポート形式ではありません。商品は 1 点に限定し、商品とバリエーションの ID は先頭にゼロのない正の整数にします。バリエーション ID は重複不可。価格は非負整数、販売可否は true または false です。

保存した [Shopify Ajax Product API](https://shopify.dev/docs/api/ajax/reference/product) の応答を使います。市場、通貨、価格の単位と時点をそろえてください。商品 ID を検証し、行順や名前、SKU ではなくバリエーション ID で照合します。為替換算はしません。

複数の差異は縦線で区切ります。不明値は CSV では空欄、JSON では null です。表計算では ID を文字列として読み込みます。ID の重複、別商品、形式不正は終了コード 2。差異があっても正常出力は 0 です。

## テスト

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Python CLI](../../src/check.py) · [Engineering review](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

自社または許可を得た商品データだけを使用し、顧客情報、Cookie、原本を Git に含めないでください。認証が必要なら所有者に引き継ぎます。店舗は変更しません。

## Conclusion

102 の価格と 106 の販売可否を再確認しましょう。[CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme) へデータを送信しません。

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Shopify.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
