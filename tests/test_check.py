import json
import tempfile
import unittest
from pathlib import Path

from src.check import compare, read_plan, read_site

EX = Path(__file__).resolve().parents[1] / "examples"


class Check(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name) / "input"

    def test_fixture_by_id(self):
        product, plan = read_plan(EX / "plan.csv")
        rows = list(compare(plan, read_site(EX / "product.json", product)))
        self.assertEqual(
            [row["variant_id"] for row in rows], list(map(str, range(101, 107)))
        )
        self.assertEqual(
            [row["result"] for row in rows],
            [
                "match",
                "price_diff",
                "available_diff",
                "not_in_snapshot",
                "unplanned",
                "unknown_available",
            ],
        )
        self.assertEqual(
            rows[1],
            {
                "variant_id": "102",
                "plan_price": 2500,
                "site_price": 2900,
                "plan_available": True,
                "site_available": True,
                "result": "price_diff",
            },
        )
        self.assertIs(rows[2]["site_available"], False)
        self.assertIsNone(rows[3]["site_price"])
        self.assertIsNone(rows[4]["plan_price"])
        self.assertIsNone(rows[5]["site_available"])

    def test_two_issues(self):
        self.assertEqual(
            next(compare({1: (5, False)}, {1: (8, True)}))["result"],
            "price_diff|available_diff",
        )

    def test_zero_is_known(self):
        self.assertEqual(
            next(compare({1: (0, False)}, {1: (0, False)}))["result"], "match"
        )
        self.assertEqual(
            next(compare({1: (0, False)}, {1: (None, True)}))["result"],
            "unknown_price|available_diff",
        )

    def test_mismatched_product(self):
        with self.assertRaisesRegex(ValueError, "Product ID"):
            read_site(EX / "product.json", 881)

    def test_duplicate_or_invalid_json(self):
        for text in [
            '{"id":1,"id":1}',
            "<html>check</html>",
            "{}",
            '{"id":1,"variants":[]}',
        ]:
            self.tmp.write_text(text, encoding="utf8")
            with self.assertRaises(ValueError):
                read_site(self.tmp, 1)

    def test_bad_fields(self):
        for item in [
            dict(id=True),
            dict(id=0),
            dict(id=1, price=True),
            dict(id=2, available=0),
            dict(id=1, price=-1),
            dict(id=1, price=1.5),
        ]:
            self.tmp.write_text(
                json.dumps(dict(id=1, variants=[item])), encoding="utf8"
            )
            with self.assertRaises(ValueError):
                read_site(self.tmp, 1)

    def test_duplicate_variant(self):
        self.tmp.write_text('{"id":1,"variants":[{"id":2},{"id":2}]}', encoding="utf8")
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            read_site(self.tmp, 1)

    def test_plan_schema(self):
        plan = (EX / "plan.csv").read_text(encoding="utf8")
        for text in [
            "",
            plan.replace("price", "Price"),
            plan.replace("true", "1"),
            plan.replace("2500", "25.00"),
            plan.replace("101", "102"),
            plan.replace("880", "881", 1),
            plan.replace("101", "=101"),
            plan.replace(",106", ",106,"),
        ]:
            self.tmp.write_text(text, encoding="utf8")
            with self.assertRaises(ValueError):
                read_plan(self.tmp)

    def test_large_id(self):
        key = 9007199254740993
        self.assertEqual(next(compare({key: (1, True)}, {}))["variant_id"], str(key))
