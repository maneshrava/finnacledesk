# Execution Plan - Module 3a: Expense Claims Tool

## Files to Change

### 1. `finnacle_mcp_server/server.py`
**What:** Add the `get_my_expense_claims` tool after the existing "Module 3a" comment marker.

**Changes:**
- Import the `csv` module at the top (for reading the CSV file)
- Import `Path` from `pathlib` (for constructing the file path)
- Define an empty Pydantic input model: `class GetMyExpenseClaimsInput(BaseModel): pass`
- Define the tool function with the `@mcp.tool()` decorator
- Read the asker_id from context using `asker_id_from(ctx)`
- Validate that asker_id is present (raise ValueError if not)
- Read and parse `data/expense_claims.csv` using `csv.DictReader` with UTF-8 encoding
- Filter claims where `employee_id` matches the asker
- Sort filtered claims by `submitted_on` descending (newest first)
- Return the claims as a JSON string
- Log the call using `logger.info()`

**Lines of code:** Approximately 35-40 lines

## Tests to Run

### 1. Locked Unit Tests
**Command:** `uv run pytest tests/test_module3a.py`
**Purpose:** Verify all 7 test cases pass (tool exists, filtering, sorting, fields, no inputs, error handling, empty results)

### 2. Integration Test - E017
**Command:** `uv run tools_check.py --as E017`
**Purpose:** Verify employee E017 sees only their claim (EXP-0033)

### 3. Integration Test - E012
**Command:** `uv run tools_check.py --as E012`
**Purpose:** Verify employee E012 sees only their claims (EXP-0031, EXP-0027) in correct order

### 4. System Validation
**Command:** `uv run check.py`
**Purpose:** Verify all system checks pass

## What Will Not Be Done

This module focuses solely on adding the tool to the MCP server. These items are explicitly out of scope:

1. **No agent integration** - The handler/agent that decides when to call this tool comes in Module 3b
2. **No chat page testing** - Until Module 3b, the chat page can't use this tool, so testing is via CLI only
3. **No CSV validation** - The tool assumes the CSV is well-formed with headers; no validation of CSV structure
4. **No data transformation** - Dates and amounts stay as strings; no type conversion or formatting
5. **No employee validation** - Unknown employee IDs simply return empty arrays; no check against `employees.csv`
6. **No additional test file** - The locked tests are sufficient; no custom tests needed
7. **No modification of other files** - `mcp_runtime.py`, `handler.py`, `pyproject.toml`, and all test files remain unchanged

## Implementation Order

1. Add imports (`csv`, `Path`)
2. Define the empty Pydantic input model
3. Define the tool function with detailed docstring
4. Implement the tool logic (read asker, validate, read CSV, filter, sort, return JSON)
5. Run all tests to verify

This is one unit of work that will be completed in a single code generation pass.
