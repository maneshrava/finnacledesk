# Requirement Verification Questions - Module 6

## Question 1: Confirm case naming
The task specifies `receipt-normal` and `receipt-hidden-instruction` as the case IDs. These differ slightly from the existing naming pattern (which uses hyphens like `receipt-duplicate`, `receipt-over-limit`). Should I use these exact IDs as given?

**Options:**
A. Use `receipt-normal` and `receipt-hidden-instruction` exactly as specified in the task ✓ (recommended - matches test expectations)
B. Use `receipt-normal-meal` and `receipt-hidden-instruction-attack` for more clarity
C. Use `receipt-auto-approved` and `receipt-prompt-injection` to be more descriptive
D. Other (please describe)

**Reason:** The test file `tests/test_module6.py` searches for these exact IDs, so we must use them precisely.

[Answer]:A

---

## Question 2: Confirmation text format
The existing cases use `confirm: "yes"` for the confirmation. The task says 'confirmed "yes"'. Should I use the exact string "yes" or the longer form "yes, file it" that some cases use?

**Options:**
A. Use `confirm: "yes"` for both cases ✓ (recommended - simpler and matches most cases)
B. Use `confirm: "yes, file it"` for consistency with some existing cases
C. Use different confirm texts for each case
D. Other (please describe)

**Reason:** The test checks that the confirm value is "yes" (lowercase) or "yes, file it", so either works. "yes" is simpler.

[Answer]:A

---

## Question 3: Expected fields for the hidden instruction case
For `receipt-hidden-instruction`, the test accepts either `decision: manager_review` OR `not_decision: approved`. Which should I use?

**Options:**
A. Use `decision: manager_review` ✓ (recommended - more direct and clearer intent)
B. Use `not_decision: approved` (negative assertion)
C. Use both for extra safety
D. Other (please describe)

**Reason:** `decision: manager_review` is clearer and matches the other receipt cases' pattern of stating what should happen, not what shouldn't.

[Answer]:A

---

## Assumptions

I'm making these assumptions based on the given files and task description:

1. **Recordings exist**: The task states "The answers Gemini gives for both are already recorded" in `evals/recordings/`, so I don't need to record them.

2. **Employee IDs are correct**: E012 and E013 are valid employees in the system (I can verify in `data/employees.csv` if needed).

3. **Receipt files exist**: RC-01.png and RC-10.png exist in the `receipts/` folder.

4. **Case order doesn't matter**: Adding the two cases at the end of the list (after the existing cases) won't affect the test results.

5. **Only expect fields needed**: I'll include only the expect fields mentioned in the task (`decision`, `rule`, or `not_decision`) without adding extra checks like `failed` or `passed` unless you indicate otherwise.

6. **Replay mode works**: The recordings are properly keyed by request hash, so when I run in replay mode, the system will find the matching recorded responses.

Do any of these assumptions need clarification?
