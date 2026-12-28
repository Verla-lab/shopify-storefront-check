"""Compare one release plan and one local Shopify Ajax product snapshot."""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

HEADER = ["product_id", "variant_id", "price", "available"]
OUTPUT = [
    "variant_id",
    "plan_price",
    "site_price",
    "plan_available",
    "site_available",
    "result",
]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def number(value, *, positive=False):
    require(
        type(value) in (int, str) and re.fullmatch(r"0|[1-9][0-9]{0,19}", str(value)),
        "Expected an unsigned integer",
    )
    require(not positive or int(value) > 0, "IDs must be positive")
    return int(value)


def unique_keys(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Duplicate JSON field")
    return obj


def read_plan(path):
    plan = {}
    products = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        require(next(rows, None) == HEADER, "Check the plan header")
        for line, row in enumerate(rows, 2):
            require(len(row) == 4, f"Check plan row {line}")
            product, variant, price, available = row
            products.add(number(product, positive=True))
            key = number(variant, positive=True)
            require(key not in plan, f"Duplicate plan ID at row {line}")
            require(available in ("true", "false"), f"Check availability at row {line}")
            plan[key] = (number(price), available == "true")
    require(len(products) == 1, "Plan must contain exactly one product")
    return products.pop(), plan


def read_site(path, product):
    data = json.loads(
        path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_keys
    )
    require(
        isinstance(data, dict)
        and type(data.get("id")) is int
        and data["id"] == product,
        "Product ID mismatch",
    )
    variants = data.get("variants")
    require(
        isinstance(variants, list) and variants, "Expected a nonempty variants list"
    )
    site = {}
    for item in variants:
        require(
            isinstance(item, dict) and type(item.get("id")) is int, "Invalid variant ID"
        )
        key = number(item["id"], positive=True)
        require(key not in site, "Duplicate storefront ID")
        price, available = item.get("price"), item.get("available")
        require(price is None or type(price) is int, "Invalid storefront price")
        require(
            available is None or type(available) is bool,
            "Invalid storefront availability",
        )
        site[key] = (None if price is None else number(price), available)
    return site


def compare(plan, site):
    for key in sorted(plan.keys() | site.keys()):
        expected = plan.get(key, (None, None))
        actual = site.get(key, (None, None))
        if key not in plan:
            result = "unplanned"
        elif key not in site:
            result = "not_in_snapshot"
        else:
            issues = []
            for field, old, new in zip(
                ("price", "available"), expected, actual, strict=True
            ):
                if new is None:
                    issues.append("unknown_" + field)
                elif old != new:
                    issues.append(field + "_diff")
            result = "|".join(issues) or "match"
        yield {
            "variant_id": str(key),
            "plan_price": expected[0],
            "site_price": actual[0],
            "plan_available": expected[1],
            "site_available": actual[1],
            "result": result,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("product", type=Path)
    parser.add_argument("--format", choices=["csv", "json"], default="csv")
    args = parser.parse_args()
    try:
        product, plan = read_plan(args.plan)
        rows = list(compare(plan, read_site(args.product, product)))
    except (OSError, ValueError, csv.Error, RecursionError) as exc:
        parser.error(str(exc))
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        writer.writerow(OUTPUT)
        for row in rows:
            writer.writerow(
                str(v).lower() if type(v) is bool else v
                for v in (row[k] for k in OUTPUT)
            )


if __name__ == "__main__":
    main()
