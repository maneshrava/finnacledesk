# Requirements - Module 3a: Expense Claims Tool

## Goal
Add a secure MCP tool `get_my_expense_claims` to `finnacle_mcp_server/server.py` that returns an employee's own expense claims as a JSON array, sorted newest first. The tool enforces data privacy by reading who is asking from the system (via request metadata), never from the AI model.

## Functional Requirements

### FR1: Return Only the Asker's Claims
The tool must read `data/expense_claims.csv` and return only the claims where `employee_id` matches the asker. The asker's employee ID comes from `ctx.request_context.meta.asker_id` (an object attribute, not a dictionary key), read using `getattr(ctx.request_context.meta, "asker_id", None)`.

**Test:** `test_an_employee_sees_only_their_own_claims()` verifies E017 sees only EXP-0033. `test_claims_come_newest_first()` verifies E012 sees only their two claims.

### FR2: Sort Claims Newest First
Claims must be sorted by the `submitted_on` date field in descending order (most recently submitted first).

**Test:** `test_claims_come_newest_first()` verifies E012's claims return as `["EXP-0031", "EXP-0027"]` (submitted 2026-12-02 before 2026-11-21).

### FR3: Return Complete Claim Records as JSON
Each claim must include all 8 fields from the CSV, returned as strings exactly as stored: `claim_id`, `employee_id`, `expense_date`, `vendor`, `category`, `amount`, `status`, `decided_by`, `submitted_on`. Dates stay in YYYY-MM-DD format, amounts stay as numeric strings representing rupees.

**Test:** `test_each_claim_has_the_described_fields()` verifies all 8 fields are present and `expense_date` equals `"2026-12-07"` (string comparison).

### FR4: Return Empty Array for Employees with No Claims
If an employee has zero claims in the CSV (or the employee ID doesn't exist), return an empty JSON array `[]`.

**Test:** `test_an_unknown_employee_gets_no_claims()` verifies `claims_for("E999") == []`.

### FR5: Accept No Inputs
The tool must have no input parameters. The Pydantic input model must accept no fields, ensuring the AI model cannot specify an employee ID in the tool arguments.

**Test:** `test_the_tool_takes_no_inputs()` verifies the tool's `inputSchema` has no properties.

### FR6: Reject Calls Without Asker Identification
If `asker_id` is missing from the request metadata (None or absent), the tool must raise a `ValueError` with a message containing the word "asker".

**Test:** `test_a_call_with_no_asker_is_refused()` verifies the call returns `isError=True` and the error message contains "asker" (case-insensitive).

### FR7: Provide Detailed Tool Description
The tool's docstring (visible to the AI model) must describe:
- What it returns: a JSON array of expense claims
- All 8 fields with their formats (dates as YYYY-MM-DD, amounts in rupees)
- Sorting order: newest first by submission date
- That it takes no input (the asker is identified by the system)

**Test:** Manual review during code generation plan approval; enables the future agent (Module 3b) to use the tool correctly.

## Guardrails

### G1: Asker Identity Comes from System, Never from Model
The employee ID must only come from `ctx.request_context.meta.asker_id`, which the desk's `mcp_runtime.py` sets. The tool must have zero input parameters, so the AI model has no way to specify an employee ID, preventing it from requesting another employee's claims.

**Enforcement:** 
- Use `getattr(ctx.request_context.meta, "asker_id", None)` to read the asker
- Define an empty Pydantic input model: `class GetMyExpenseClaimsInput(BaseModel): pass`
- Raise `ValueError` if `asker_id` is None

**Test:** `test_the_tool_takes_no_inputs()` verifies zero input parameters. `test_a_call_with_no_asker_is_refused()` verifies missing asker causes an error.

### G2: Log to Standard Error Only
The MCP server communicates with the desk over standard output using JSON-RPC. Any print to standard output breaks the connection. All logging must use `logger.info()` or `logger.error()`, which write to standard error.

**Enforcement:** Use `logger.info("get_my_expense_claims called by %s", asker_id)` matching the `search_handbook` pattern. Never use `print()`.

**Test:** Integration test via `tools_check.py` (if the tool prints to stdout, the MCP connection breaks and the script fails).

### G3: Preserve Library Versions and Files
Must not modify `pyproject.toml`, `mcp_runtime.py`, `tests/test_module3a.py`, or any file except `finnacle_mcp_server/server.py`.

**Enforcement:** Only add code to `server.py` after the "Module 3a" comment marker.

**Test:** Manual review during execution plan approval. The checklist confirms "Only finnacle_mcp_server/server.py changes".

### G4: Use Exact MCP Library Version
Must use `mcp==1.30.0` as pinned in `pyproject.toml`. If this version seems incorrect, check PyPI before changing it (these versions are newer than most AI training data).

**Enforcement:** No changes to dependencies.

**Test:** Visual inspection during code generation plan review.

## Testing Strategy

### Unit Tests (Automated)
All tests in `tests/test_module3a.py` must pass:
- Run: `uv run pytest tests/test_module3a.py`
- Expected: All 7 tests pass
- Tests cover: tool existence, claim filtering, sorting, field structure, no inputs, error handling, empty results

### Integration Tests (CLI)
The `tools_check.py` script calls the tool through MCP as the desk will:
- Run: `uv run tools_check.py --as E017`
- Expected: Prints 1 claim (EXP-0033 only), no other employee's claims
- Run: `uv run tools_check.py --as E012`
- Expected: Prints 2 claims (both belonging to E012)

### System Validation
The `check.py` script must pass all checks:
- Run: `uv run check.py`
- Expected: All checks pass

## Success Criteria
The module is complete when:
1. ✓ `uv run pytest tests/test_module3a.py` - all tests pass
2. ✓ `uv run tools_check.py --as E017` - lists EXP-0033 and no claim of any other employee
3. ✓ `uv run tools_check.py --as E012` - lists only E012's claims
4. ✓ `uv run check.py` - passes every line
