# Code Generation Plan: Module 4 — decide_claim()

## Steps

- [x] **Step 1:** Parse the expense date from string to `datetime.date` using `date.fromisoformat(claim["expense_date"])`.

- [x] **Step 2:** Build the duplicate detection set once at the start: iterate through `earlier_claims`, normalize each vendor with `" ".join(vendor.lower().split())`, and add `(normalized_vendor, expense_date)` tuples to a set.

- [x] **Step 3:** Normalize the current claim's vendor the same way: `" ".join(claim["vendor"].lower().split())`.

- [x] **Step 4:** Implement FIN-001 (meal limit check): Look up the grade in `rules["meal_limit"]`. If the grade is not in the dictionary or the amount exceeds the limit, the check fails. Record the check with rule_id "FIN-001", name "Meal limit for grade", checked string showing the amount vs limit, and passed boolean.

- [x] **Step 5:** Implement FIN-003 (deadline check): Calculate `(today - expense_date).days` and compare against `rules["max_age_days"]`. If the age exceeds the limit, the check fails. Record the check with rule_id "FIN-003", name "Claim age deadline", checked string showing the age vs limit, and passed boolean.

- [x] **Step 6:** Implement FIN-008 (duplicate check): Check if `(normalized_vendor, claim["expense_date"])` exists in the earlier claims set. If found, the check fails. Record the check with rule_id "FIN-008", name "Duplicate claim check", checked string describing the vendor and date comparison, and passed boolean.

- [x] **Step 7:** Implement the decision logic: If the duplicate check (FIN-008) fails, return `{"decision": "refused", "decided_by": "FIN-008", "checks": [...]}`. Else if the deadline check (FIN-003) fails, return `{"decision": "refused", "decided_by": "FIN-003", "checks": [...]}`. Else if the meal limit check (FIN-001) fails, return `{"decision": "manager_review", "decided_by": "", "checks": [...]}`. Else all checks passed, return `{"decision": "approved", "decided_by": "AUTO-001", "checks": [...]}`.

- [x] **Step 8:** Run `uv run pytest tests/test_module4.py` to verify all 11 tests pass.

- [x] **Step 9:** Run `uv run pytest` to verify all tests (including earlier modules) still pass.

- [x] **Step 10:** Run the integration test: `uv run ask.py --receipt receipts/RC-14.png --as E012` followed by `uv run ask.py "Yes, file it" --as E012`, and verify the result is "Approved automatically (AUTO-001)".

- [x] **Step 11:** Run `uv run check.py` to verify code quality and style checks pass.

## Notes

- **Vendor normalization:** `" ".join(vendor.lower().split())` handles leading/trailing spaces, extra internal spaces, and case insensitivity in one expression. `split()` with no arguments splits on any whitespace and removes empty strings, then `join()` reassembles with single spaces.

- **Date comparison:** Using `datetime.date` objects ensures we compare dates correctly, not string values. The deadline calculation `(today - expense_date).days` gives the age in whole days.

- **Check strings:** Each `checked` field should be human-readable and show what was compared. For example: "₹2500 against limit ₹2500 for grade 3" or "31 days old, deadline is 30 days" or "vendor 'cafe aroma' on 2026-12-07 matches earlier claim".

- **Fail-safe logic:** The decision logic ensures that anything unclear (no limit for the grade, over the limit) goes to manager_review, never to approved. Only when all three checks pass does the claim get approved.
