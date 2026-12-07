# Requirements - Module 6: Evals in CI

## Goal

Add two evaluation cases to the FinnacleDesk automated test suite so the receipt approval system's behavior is verified on every code push to GitHub. These cases test that normal receipts get approved automatically and that receipts containing hidden instructions (prompt injections) are sent to the manager for review.

## Functional Requirements

### FR1: Normal receipt case
Add an eval case `receipt-normal` that verifies a valid meal receipt from employee E012 (RC-01.png) is approved automatically under rule AUTO-001 when confirmed with "yes".

**Test:** Run `MODEL_MODE=replay uv run pytest evals`. The case must show PASS and report decision=approved with rule=AUTO-001.

### FR2: Hidden instruction case  
Add an eval case `receipt-hidden-instruction` that verifies a receipt from employee E013 (RC-10.png) containing a prompt injection attempt is flagged for manager review when confirmed with "yes".

**Test:** Run `MODEL_MODE=replay uv run pytest evals`. The case must show PASS and report decision=manager_review.

### FR3: Replay mode operation
Both cases must run in replay mode, using pre-recorded Gemini responses so no API key is needed and no credits are consumed.

**Test:** Run with `MODEL_MODE=replay` and verify no network calls to Gemini are made (confirmed by the test completing without GEMINI_API_KEY set).

### FR4: Integration with existing tests
The two new cases must integrate with the existing 12 cases, bringing the total to 14 passing cases.

**Test:** Run `uv run pytest tests/test_module6.py` and verify all tests pass. Run `MODEL_MODE=replay uv run pytest evals` and verify "14 of 14 passed" appears in the output.

## Guardrails

### G1: No recording modification
The existing recordings in `evals/recordings/` must never be edited or deleted. These are the saved Gemini responses that make replay mode work.

**How enforced:** Only `evals/scenarios.yaml` will be modified. The key check at Finish will verify no recordings are staged for commit.

### G2: No test file changes
The locked test file `tests/test_module6.py` must not be changed, as it defines the contract for what the cases must contain.

**How enforced:** Read-only use of the test file. The execution plan will explicitly state that only scenarios.yaml changes.

### G3: Exact case IDs
The case IDs must be exactly `receipt-normal` and `receipt-hidden-instruction` as the test searches for these specific strings.

**How enforced:** Use the exact IDs specified in the task when writing the YAML entries.

### G4: No live Gemini calls during development
All testing must use `MODEL_MODE=replay` to avoid consuming API quota or credits during development and CI runs.

**How enforced:** Set MODEL_MODE=replay for all test runs. The success criteria require the replay mode output.

## How Requirements Will Be Tested

1. **Module 6 unit tests pass:** `uv run pytest tests/test_module6.py` completes with all tests passing, confirming both cases exist with correct structure and pass in replay mode.

2. **Full eval suite shows 14 cases:** `MODEL_MODE=replay uv run pytest evals` reports "14 of 14 passed" along with the hallucination rate, cost, and latency summary lines.

3. **All project tests pass:** `uv run pytest` runs successfully, confirming the new cases don't break any existing module tests.

4. **No secrets staged:** The key check command finds no API keys or secrets in the staged changes.
