<h1 align="center">用 Python 核对 Shopify 商品各规格的价格与可售状态</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Shopify 商品页显示有货，起售价也没变。可蓝色 S 码真的能买到吗？白色 M 码有没有涨价？把上架清单和保存的前台商品数据放在一起，先找出需要复核的规格。

示例数据为虚构，运行时不用连接店铺。若要在自有系统中单独测试验证码流程，可了解 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme)。

## 快速上手

在项目根目录用 Python 3.12 运行，不需要安装依赖或配置密钥。第一条命令显示 CSV，第二条保存 JSON。

```sh
python3 src/check.py examples/plan.csv examples/product.json
python3 src/check.py examples/plan.csv examples/product.json --format json > comparison.json
```

[plan.csv](../../examples/plan.csv) + [product.json](../../examples/product.json) → [report.csv](../../examples/report.csv) · [report.json](../../examples/report.json)

## 如何读懂这六行结果

```csv
variant_id,plan_price,site_price,plan_available,site_available,result
101,2500,2500,true,true,match
102,2500,2900,true,true,price_diff
103,2800,2800,true,false,available_diff
104,2800,,false,,not_in_snapshot
105,,3000,,true,unplanned
106,3000,3000,true,,unknown_available
```

先看 102：计划价格是 2500，前台却是 2900。103 的价格正确，但蓝色 S 码显示不可购买。106 则缺少可售字段，不能把它当成售罄。

只有 101 两项都对得上。104 没出现在快照里，105 不在计划中。先确认快照是否完整，再决定是否要改商品。报告无法证明规格已删除，也不代表实际库存数量。

## 换成自己的商品

```csv
product_id,variant_id,price,available
880,101,2500,true
```

按样本 CSV 的表头填写上架清单，这是项目自定义格式，不是 Shopify 导入模板。每次只比一个商品，商品和规格 ID 都用无前导零的正整数，规格 ID 不能重复。价格为非负整数，可售状态写 true 或 false。

另一份输入是保存好的 [Shopify Ajax Product API](https://shopify.dev/docs/api/ajax/reference/product) 响应。先确认市场、币种、价格原始单位和时间窗口一致。工具核对商品 ID 后，按规格 ID 匹配，不依赖行号、名称或 SKU，也不会换算货币。

同一规格的两项差异用竖线分隔。未知值在 CSV 中留空，在 JSON 中为 null。用表格软件打开时请把 ID 列设成文本。重复 ID、商品不匹配或格式错误会以退出码 2 停止；成功生成报告则返回 0，即使有差异。

## 运行测试

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Python CLI](../../src/check.py) · [Engineering review](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

仅使用自有或获授权的商品数据，不要提交顾客资料、Cookie 或原始文件。需要验证时交由店主处理。工具不会修改店铺。

## Conclusion

先复核 102 的价格，再确认 106 的可售状态。脚本不会把数据发送给 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme)。

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Shopify.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
