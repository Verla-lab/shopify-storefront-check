"""Run the CLI, compare both formats and ensure a broken snapshot fails closed."""

import csv
import io
import json
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
cmd = [sys.executable, "src/check.py", "examples/plan.csv"]
for fmt in ("csv", "json"):
    report = subprocess.check_output(
        [*cmd, "examples/product.json", "--format", fmt], cwd=root, text=True
    )
    if report != (root / "examples" / f"report.{fmt}").read_text(encoding="utf8"):
        raise SystemExit(f"{fmt} example out of date")
    if fmt == "csv":
        rows = list(csv.DictReader(io.StringIO(report)))
        if rows[1]["site_price"] != "2900" or rows[2]["site_available"] != "false":
            raise SystemExit("Check CSV column alignment")
    elif json.loads(report)[5]["site_available"] is not None:
        raise SystemExit("Missing availability should be null")
    print(fmt, "OK")
bad = subprocess.run([*cmd, "examples/plan.csv"], capture_output=True, cwd=root)
if bad.returncode != 2 or bad.stdout:
    raise SystemExit("Expected input error with no output")
print("invalid snapshot: OK")
