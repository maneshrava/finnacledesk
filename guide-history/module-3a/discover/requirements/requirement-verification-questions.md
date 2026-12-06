# Requirements Verification Questions - Module 3a

Please answer each question by filling in the `[Answer]:` line. Choose from options A-D or write your own for "Other".

---

## Question 1: Error handling when asker_id is missing

When a call arrives with no `asker_id` in the request metadata, what should the tool do?

A. Raise a `ValueError` with message "No asker_id in request metadata"  
B. Raise a `RuntimeError` with message "Missing asker identification"  
C. Return an empty list (no claims)  
D. **[Recommended]** Raise a `ValueError` with message that includes "asker" (to match test expectations)

**Why D:** The locked test `test_a_call_with_no_asker_is_refused()` checks that the error message contains "asker" (case-insensitive). A clear ValueError makes the security boundary explicit.

[Answer]:D

---

## Question 2: Return format when employee has no claims

When a valid employee ID has zero claims in the CSV (like E999 in the test), what should the tool return?

A. `{"claims": [], "count": 0}`  
B. `[]` (empty JSON array)  
C. **[Recommended]** `[]` (empty JSON array)  
D. Other (please describe)

**Why C:** The locked test `test_an_unknown_employee_gets_no_claims()` expects `assert claims_for("E999") == []`. Simplest format matches test expectations.

[Answer]:C

---

## Question 3: CSV parsing approach

How should the tool read and parse the expense_claims.csv file?

A. Use Python's built-in `csv.DictReader`  
B. **[Recommended]** Use Python's built-in `csv.DictReader` with explicit UTF-8 encoding  
C. Use pandas library  
D. Other (please describe)

**Why B:** Minimal dependencies (no pandas needed), standard library is reliable, UTF-8 handles any special characters in vendor names. Matches the simplicity of the project.

[Answer]:B

---

## Question 4: Date and amount data types in returned JSON

The CSV has text fields. How should dates and amounts be returned in the JSON?

A. Convert dates to datetime objects and amounts to float/Decimal  
B. **[Recommended]** Return dates and amounts as strings, exactly as stored in CSV  
C. Convert amounts to integers (paise/cents)  
D. Other (please describe)

**Why B:** The test `test_each_claim_has_the_described_fields()` checks `claim["expense_date"] == "2026-12-07"` (string comparison). The description says "dates as YYYY-MM-DD, amounts in rupees" but means format description, not type conversion. Keep it simple; return CSV data as-is.

[Answer]:B

---

## Question 5: Sorting mechanism for "newest first"

The CSV has `submitted_on` and `expense_date` fields. Which should determine "newest first" ordering?

A. Sort by `expense_date` descending  
B. **[Recommended]** Sort by `submitted_on` descending  
C. Sort by `claim_id` descending (assuming sequential)  
D. Other (please describe)

**Why B:** "Newest first" in a business context typically means most recently submitted claims appear first. The test `test_claims_come_newest_first()` expects `["EXP-0031", "EXP-0027"]` for E012. Looking at the CSV: EXP-0031 submitted 2026-12-02, EXP-0027 submitted 2026-11-21. This confirms: sort by `submitted_on` descending.

[Answer]:B

---

## Question 6: Tool description specificity

How detailed should the tool's docstring be for the AI model?

A. Brief: "Returns expense claims for the requesting employee"  
B. **[Recommended]** Detailed: List all 8 fields with format notes (dates YYYY-MM-DD, amounts in rupees), JSON array structure, sorting order, and that it takes no input  
C. Medium: List fields but no format details  
D. Other (please describe)

**Why B:** The rules say "Write the tool's description for the AI model: what it returns, each field and its format (dates as YYYY-MM-DD, amounts in rupees), and that it takes no input." The checklist confirms: "The tool's description states what it returns, each field and its format (dates YYYY-MM-DD, amounts in rupees), and that it takes no input." An agent reading this needs enough detail to interpret and present the data correctly to users.

[Answer]:B

---

## Assumptions

Based on the task, tests, and existing code, I'm making these assumptions:

1. **File path**: The CSV is at `data/expense_claims.csv` relative to the project root (same level as `server.py`)
2. **All CSV fields are included**: The tool returns all 8 columns from the CSV for each matching claim
3. **No data transformation**: Values stay as strings from CSV; no type conversion or validation
4. **Case-sensitive employee ID matching**: Employee IDs match exactly as written (E012 ≠ e012)
5. **CSV headers are present**: First row of CSV contains column names
6. **Logging level**: Use `logger.info()` for the successful call log, matching the `search_handbook` pattern

Please fill in your answers, and let me know if any assumptions should change.
