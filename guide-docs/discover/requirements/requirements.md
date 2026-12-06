# Requirements: Module 4 — Claim Decision in Code

## Goal
Implement `decide_claim()` in `claim_rules.py` to approve, refuse, or escalate expense claims using three finance rules applied in pure Python. The function must be deterministic, testable, and immune to prompt injection because all decisions happen in code, never in an AI model.

## Functional Requirements

**FR1: FIN-001 Meal Limit by Grade**
Check that the claim amount is at or under the meal limit for the employee's grade. The limit comes from `rules["meal_limit"]`, a dictionary mapping grade strings ("1", "2", "3") to rupee amounts (1500.0, 2000.0, 2500.0). If the grade is not in the dictionary or is an empty string, the check fails because we cannot verify compliance. Test: compare `claim["amount"]` against `rules["meal_limit"].get(claim["grade"])`.

**FR2: FIN-003 Claim Age Deadline**
Check that the expense is at most `max_age_days` old (30 days passes, 31 or more fails). Parse `claim["expense_date"]` (a string in YYYY-MM-DD format) as a `datetime.date`, and calculate the difference from `today` (also a `datetime.date`). Test: `(today - expense_date).days <= rules["max_age_days"]`.

**FR3: FIN-008 Duplicate Detection**
Refuse claims that duplicate an earlier one: same vendor and same expense date. Build a set of `(normalized_vendor, expense_date)` pairs from `earlier_claims` once at the start. Normalize each vendor by converting to lowercase, stripping leading/trailing spaces, and collapsing consecutive spaces to one space using `" ".join(vendor.split())`. Check the current claim's normalized vendor and date against this set. Test: `(normalized_vendor, claim["expense_date"]) in earlier_set`.

**FR4: Decision Logic**
Run the three checks in order (FIN-001, FIN-003, FIN-008) and return:
- `"refused"` with `decided_by` "FIN-008" if the duplicate check fails, else "FIN-003" if the deadline check fails. Duplicate refusals take precedence.
- `"approved"` with `decided_by` "AUTO-001" only if all three checks pass.
- `"manager_review"` with `decided_by` "" (empty string) if the meal limit fails or if anything is unclear (such as an unknown grade). Anything not clearly approvable goes to a person, never to automatic approval.

**FR5: Check Structure**
Each check in the returned `checks` list must include four fields:
- `rule_id`: "FIN-001", "FIN-003", or "FIN-008"
- `name`: a short descriptive name (e.g., "Meal limit for grade")
- `checked`: a plain-English string describing what was compared (e.g., "₹2600 against limit ₹2500 for grade 3")
- `passed`: boolean, True if the check passed, False otherwise

## Guardrails

**G1: Pure Function**
`decide_claim()` makes no external calls: no AI model, no file I/O, no database query, no system clock. Everything it needs arrives as arguments. This makes the function easy to test, easy to audit, and impossible for an attacker to manipulate with crafted input text. A model can be fooled; code that checks facts cannot.

**G2: Fail-Safe to Manager Review**
When the function cannot clearly approve a claim (unknown grade, missing limit, or over the limit), it returns `"manager_review"`, never `"approved"`. This ensures that edge cases and unclear situations are reviewed by a person, not silently approved.

**G3: Deterministic Duplicate Check**
The duplicate check is a single set lookup after building the set once from `earlier_claims`. This is O(n) to build and O(1) per check, so it scales efficiently. Vendor normalization is consistent: `" ".join(vendor.split())` strips leading/trailing spaces and collapses any sequence of whitespace to one space, so "Cafe  Aroma ", "CAFE AROMA", and "cafe aroma" all match.

## How Each Requirement Will Be Tested

**FR1 (FIN-001 Meal Limit):** `test_exactly_at_the_meal_limit_passes` checks that ₹2500 for grade 3 passes. `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval` checks that ₹2501 goes to manager review. `test_the_limit_depends_on_the_grade` checks that ₹1800 for grade 1 fails but passes for grade 2. `test_no_known_limit_for_the_grade_goes_to_the_manager` checks that an empty grade string goes to manager review.

**FR2 (FIN-003 Deadline):** `test_thirty_days_old_passes` checks that an expense from 2026-11-09 (exactly 30 days before 2026-12-09) passes. `test_thirty_one_days_old_is_refused_by_fin_003` checks that an expense from 2026-11-08 (31 days before) is refused with `decided_by` "FIN-003".

**FR3 (FIN-008 Duplicate):** `test_a_duplicate_is_refused_by_fin_008` checks that "Cafe  Aroma " on 2026-12-07 is refused when an earlier claim has "CAFE AROMA" on the same date. `test_same_vendor_on_another_day_is_not_a_duplicate` checks that the same vendor on a different date is not flagged.

**FR4 (Decision Logic):** `test_a_claim_that_passes_all_three_rules_is_approved` checks that a claim passing all rules returns `"approved"` with `decided_by` "AUTO-001". `test_a_duplicate_wins_over_the_deadline` checks that when both FIN-008 and FIN-003 fail, FIN-008 takes precedence.

**FR5 (Check Structure):** `test_each_check_says_what_was_compared` verifies that every check has a `checked` field (non-empty string) and a `passed` field (boolean).

All tests run with `uv run pytest tests/test_module4.py`, and the full suite runs with `uv run pytest`. The integration test files a receipt (RC-14) as employee E012 and confirms automatic approval. `uv run check.py` verifies code style and that no API keys are embedded.
