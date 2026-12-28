<h1 align="center">Python으로 Shopify 옵션별 가격과 구매 가능 여부 확인하기</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Shopify에서 티셔츠가 판매 중이고 최저가도 맞습니다. 그런데 파란색 S를 살 수 있을까요? 흰색 M의 가격은 얼마일까요? 상품을 수정하기 전에 출시 계획과 저장해 둔 스토어 데이터를 비교해 보세요.

가상 데이터를 사용하며 스토어에 접속하지 않습니다. 직접 관리하는 시스템에서 CAPTCHA를 별도로 테스트하려면 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme) 정보를 참고하세요.

## 빠른 시작

프로젝트 최상위 폴더에서 Python 3.12로 실행하세요. 패키지나 키가 필요 없습니다. 첫 명령은 CSV를 표시하고 두 번째는 JSON을 저장합니다.

```sh
python3 src/check.py examples/plan.csv examples/product.json
python3 src/check.py examples/plan.csv examples/product.json --format json > comparison.json
```

[plan.csv](../../examples/plan.csv) + [product.json](../../examples/product.json) → [report.csv](../../examples/report.csv) · [report.json](../../examples/report.json)

## 여섯 행 읽는 법

```csv
variant_id,plan_price,site_price,plan_available,site_available,result
101,2500,2500,true,true,match
102,2500,2900,true,true,price_diff
103,2800,2800,true,false,available_diff
104,2800,,false,,not_in_snapshot
105,,3000,,true,unplanned
106,3000,3000,true,,unknown_available
```

102의 계획 가격은 2500이지만 스토어 가격은 2900입니다. 103은 가격이 맞아도 구매할 수 없습니다. 106은 구매 가능 여부가 누락된 것이므로 품절로 판단하지 마세요.

두 항목이 모두 일치하는 옵션은 101뿐입니다. 104는 저장한 데이터에, 105는 계획에 없습니다. 먼저 데이터가 완전한지 확인하세요. 보고서로 삭제 여부나 재고 수량은 알 수 없습니다.

## 내 상품으로 확인하기

```csv
product_id,variant_id,price,available
880,101,2500,true
```

샘플 CSV의 헤더를 그대로 쓰세요. Shopify 가져오기 형식이 아닌 자체 양식입니다. 상품은 하나만, 옵션 ID는 중복 없이 입력합니다. ID는 앞에 0이 없는 양의 정수, 가격은 0 이상의 정수, 구매 가능 여부는 true 또는 false입니다.

저장한 [Shopify Ajax Product API](https://shopify.dev/docs/api/ajax/reference/product) 응답을 준비하세요. 시장, 통화, 가격 단위와 시점이 같은지 확인하세요. 프로그램은 상품 ID를 확인한 뒤 행 순서나 이름, SKU 대신 옵션 ID로 비교합니다. 환율은 적용하지 않습니다.

차이가 여러 개면 세로줄로 구분합니다. 알 수 없는 값은 CSV에서는 빈칸, JSON에서는 null입니다. 스프레드시트에서는 ID를 텍스트로 여세요. ID 중복, 상품 불일치, 형식 오류는 종료 코드 2를 반환합니다. 차이가 있어도 보고서를 정상 출력하면 0입니다.

## 테스트

```sh
python3 -m unittest discover -s tests -v
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Python CLI](../../src/check.py) · [Engineering review](../../REVIEW.md) · [Contributing](../../CONTRIBUTING.md) · [Security](../../SECURITY.md)

## Responsible Use

자사 또는 사용 허가를 받은 상품 데이터만 쓰세요. 고객 정보, 쿠키, 원본은 Git에 올리지 마세요. 인증이 필요하면 중단하고 소유자에게 맡기세요. 스토어를 수정하지 않습니다.

## Conclusion

102의 가격과 106의 구매 가능 여부를 확인하세요. [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=shopify-storefront-check&utm_content=repository-readme) 서비스로 데이터를 전송하지 않습니다.

## Maintainer Note

Part of CapSolver’s developer education work. Independent example; no endorsement by Shopify.

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
