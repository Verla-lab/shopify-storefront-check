# Engineering review · pending

Record reviewer, date, commit, Python version, results and sanitized evidence. No live store tested.

- [ ] Verify that the saved response and approved plan describe one product, market, currency, price unit, time window and sales context. Confirm the response is complete.
- [ ] Confirm numeric variant IDs are preserved. Check the saved price and availability at variant level, not the product summary. Availability does not measure physical inventory.
- [ ] Reproduce both output files. Check 102 (2500 → 2900), 103 (false), 104 (missing), 105 (unexpected) and 106 (unknown); 101 matches.
- [ ] Repeat with a duplicate ID, mismatched product and malformed snapshot. Expect exit 2 and empty stdout. Changes in a valid comparison do not signal a process error.
- [ ] Review the six guides and record any differences on an authorized, redacted example without committing store data. No external service is needed.

Outcome / limitations / approved scope: pending.
