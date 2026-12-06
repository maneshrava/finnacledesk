# Code Generation Plan - Module 3a: Expense Claims Tool

This plan lists every step to implement the `get_my_expense_claims` tool. Each checkbox will be ticked when that step is completed.

## Step 1: Add Required Imports
- [x] Import `csv` module at the top of `finnacle_mcp_server/server.py`
- [x] Import `Path` from `pathlib` for constructing the CSV file path

**Why:** The tool needs to read and parse the CSV file, and needs to construct the path to `data/expense_claims.csv` relative to the project root.

## Step 2: Define the Empty Pydantic Input Model
- [x] Create `class GetMyExpenseClaimsInput(BaseModel): pass` above the tool function

**Why:** This enforces that the tool accepts no input parameters. The model writes tool arguments, so an empty input model ensures the model cannot specify an employee ID.

## Step 3: Write the Tool Function Signature
- [x] Define function `get_my_expense_claims(ctx: Context) -> str:`
- [x] Add the `@mcp.tool()` decorator above the function

**Why:** The tool needs access to the Context to read the asker_id from metadata. It returns a JSON string (all MCP tools return strings).

## Step 4: Write the Detailed Docstring
- [x] Write a comprehensive docstring that describes:
  - What the tool returns (JSON array of expense claims)
  - All 8 fields with their meanings and formats
  - Date format: YYYY-MM-DD
  - Amount format: rupees (numeric string)
  - Sorting: newest first by submission date
  - That it takes no input (asker identified by system)

**Why:** The AI model reads this docstring to understand what the tool does. A detailed description ensures the future agent (Module 3b) can use the tool correctly and explain results to users.

## Step 5: Read and Validate the Asker ID
- [x] Call `asker_id = asker_id_from(ctx)` to get the employee ID from request metadata
- [x] Check if `asker_id` is None
- [x] If None, raise `ValueError("No asker identification provided")` (message must contain "asker")
- [x] Log the call: `logger.info("get_my_expense_claims called by %s", asker_id)`

**Why:** Security boundary enforcement. The test verifies the error message contains "asker". Logging matches the pattern from `search_handbook`.

## Step 6: Construct the CSV File Path
- [x] Get the project root: `project_root = Path(__file__).parent.parent`
- [x] Build the CSV path: `csv_path = project_root / "data" / "expense_claims.csv"`

**Why:** The server runs in the `finnacle_mcp_server` folder, so we need to go up one level to reach the project root where `data/` lives.

## Step 7: Read and Parse the CSV File
- [x] Open the CSV file with UTF-8 encoding: `with open(csv_path, "r", encoding="utf-8") as f:`
- [x] Create a CSV reader: `reader = csv.DictReader(f)`
- [x] Read all rows into a list: `all_claims = list(reader)`

**Why:** DictReader automatically uses the first row as headers and returns each row as a dictionary with field names as keys. UTF-8 handles any special characters in vendor names.

## Step 8: Filter Claims for the Asker
- [x] Filter the claims: `my_claims = [claim for claim in all_claims if claim["employee_id"] == asker_id]`

**Why:** Only return claims belonging to the requesting employee. This is the core security requirement.

## Step 9: Sort Claims Newest First
- [x] Sort by `submitted_on` descending: `my_claims.sort(key=lambda c: c["submitted_on"], reverse=True)`

**Why:** The requirement and test specify newest first. Sorting by `submitted_on` descending puts the most recently submitted claims first.

## Step 10: Return as JSON String
- [x] Convert to JSON: `return json.dumps(my_claims, ensure_ascii=False)`

**Why:** MCP tools return strings. The `ensure_ascii=False` preserves Unicode characters in vendor names. This matches the pattern from `search_handbook`.

## Verification Steps (After Implementation)

- [x] Run `uv run pytest tests/test_module3a.py` - all 7 tests must pass
- [x] Run `uv run tools_check.py --as E017` - must show only EXP-0033
- [x] Run `uv run tools_check.py --as E012` - must show EXP-0031 and EXP-0027 in that order
- [x] Run `uv run check.py` - all checks must pass

## Total Steps: 10 implementation steps + 4 verification steps
