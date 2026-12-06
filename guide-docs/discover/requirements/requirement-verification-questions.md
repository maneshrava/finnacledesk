# Requirements Verification Questions — Module 4

## Question 1: Vendor normalization for duplicate check
When comparing vendors for FIN-008, should we normalize by:
- A. Converting to lowercase and collapsing all consecutive spaces to one space
- B. Converting to lowercase and removing all spaces
- C. Converting to lowercase, removing leading/trailing spaces, and collapsing consecutive spaces
- D. Other (please describe)

**Recommended:** C — it handles "Cafe  Aroma " and "CAFE AROMA" as the same vendor while preserving internal word boundaries.

**Reason:** The test shows `"Cafe  Aroma "` (with extra spaces) should match `"CAFE AROMA"`. Option C is the most robust approach that handles both extra internal spaces and trailing spaces.

[Answer]:C

---

## Question 2: Date parsing and validation
When parsing `expense_date` (a string like "2026-12-07") into a date object:
- A. Use `datetime.strptime` with error handling and reject invalid dates
- B. Use `datetime.date.fromisoformat` which is strict and raises ValueError on bad input
- C. Assume the date string is always valid (since it comes from validated data)
- D. Other (please describe)

**Recommended:** C — the data comes from `claim_decision.py` which has already validated it, and the tests pass valid date strings.

**Reason:** Since this is a pure function receiving data from a trusted wrapper, we can assume inputs are valid. Adding validation here would be redundant.

[Answer]:C

---

## Question 3: Order of refusal precedence
When multiple rules fail (for example, a claim is both a duplicate and past the deadline):
- A. Duplicate (FIN-008) wins over deadline (FIN-003)
- B. Deadline (FIN-003) wins over duplicate (FIN-008)
- C. The first failed check in the order they are run
- D. Other (please describe)

**Recommended:** A — the test `test_a_duplicate_wins_over_the_deadline` explicitly checks this.

**Reason:** The test suite makes this clear: when both rules fail, `decided_by` should be "FIN-008".

[Answer]:A

---

## Question 4: Meal limit check when grade is unknown
When the employee's grade is an empty string or not in the rule card:
- A. Fail FIN-001 and send to manager_review
- B. Skip FIN-001 (mark it as passed) but send to manager_review for another reason
- C. Treat it as grade "1" (most restrictive)
- D. Other (please describe)

**Recommended:** A — anything not clearly fine goes to manager review, and an unknown grade means we can't verify the limit.

**Reason:** The test `test_no_known_limit_for_the_grade_goes_to_the_manager` shows this should go to manager review. The check should fail because we cannot verify compliance.

[Answer]:A

---

## Question 5: Return structure for each check
Each check in the `checks` list should include:
- A. rule_id, name, checked (string describing what was compared), passed (boolean)
- B. rule_id, name, reason (why it passed or failed), passed (boolean)
- C. rule_id, checked, passed (omit name)
- D. Other (please describe)

**Recommended:** A — the test `test_each_check_says_what_was_compared` verifies that each check has a "checked" field and "passed" is a boolean.

**Reason:** The test suite and docstring are clear about this structure.

[Answer]:A

---

## Assumptions

1. **Input data is valid:** Since `decide_claim()` is called by `claim_decision.py` (which loads and validates data), we assume all inputs are well-formed (dates are valid ISO format, amounts are numbers, etc.).

2. **Earlier claims list structure:** Each item in `earlier_claims` has at least `vendor` (string) and `expense_date` (string in YYYY-MM-DD format).

3. **Rules dictionary structure:** The `rules` parameter always has the structure `{"meal_limit": {"1": 1500.0, ...}, "max_age_days": 30}` as shown in the test file.

4. **Deadline calculation:** "30 days old" means the difference between `today` and `expense_date` is at most 30 days (inclusive). 31 days or more fails.

5. **Function is pure:** No side effects, no external calls, deterministic output for the same inputs — this makes it easy to test and reason about.

6. **Check names:** We will use descriptive names for the three rules that match the finance domain (e.g., "Meal limit for grade", "Claim age deadline", "Duplicate claim check").
