# Requirements - Module 1: Gemini API Call

## Goal
Implement `call_gemini(message_text, system_instruction)` in `gemini_client.py` to reliably call Google's Gemini AI model, handle transient failures with retry logic, and return accurate token usage data for cost tracking and observability.

## Functional Requirements

### FR1: Make Gemini API Call
The function must call Gemini using the google-genai library with these components:
- Create a client: `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- Call the model: `client.models.generate_content(model=MODEL_NAME, contents=message_text, config=types.GenerateContentConfig(system_instruction=system_instruction))`
- Extract the response text (or empty string if none)

**Test:** `test_it_returns_the_answer()` and `test_it_sends_the_question_and_the_instruction()` verify the call structure and response handling.

### FR2: Return Accurate Token Counts
The function must read token counts from the response's `usage_metadata` and return them mapped to handler.py's expected field names:
- `prompt_token_count` → `input_tokens`
- `candidates_token_count` → `output_tokens`  
- `total_token_count` → `total_tokens`

These counts determine LangSmith's cost tracking, so they must never be estimated or invented.

**Test:** `test_it_returns_the_real_token_counts()` verifies exact token counts are returned with correct field names.

### FR3: Measure Call Duration
The function must measure and return the total elapsed time for the call in seconds (as a float), including any retry attempts.

**Test:** `test_it_reports_how_long_the_call_took()` verifies a numeric duration is returned.

### FR4: Retry on Failure
When Gemini returns an exception (network errors, 503 overload, etc.), the function must retry with exponential backoff:
- Maximum 3 attempts total
- Wait exponentially between attempts: `wait_exponential(multiplier=1, min=1, max=4)` (approximately 1s, 2s, 4s)
- Retry on any exception from the API call

**Test:** `test_a_failure_is_retried()` verifies a failed call is retried and eventually succeeds.

### FR5: Raise Error After All Retries Fail
If all 3 attempts fail, raise `GeminiAPIError` with the message "AI service temporarily unavailable". The handler.py will convert this into a user-friendly response.

**Test:** `test_it_gives_up_after_three_attempts()` verifies exactly 3 attempts are made before raising GeminiAPIError.

### FR6: Return Dict with Required Fields
The function must return a dict containing:
```python
{
    "reply": str,  # response text, or "" if none
    "usage_metadata": {
        "input_tokens": int,
        "output_tokens": int,
        "total_tokens": int
    },
    "duration": float  # seconds including retries
}
```

**Test:** All tests verify this structure is returned correctly.

## Guardrails

### G1: API Key Security
The API key must only be read from the environment variable `GEMINI_API_KEY` (loaded from `.env` via `load_dotenv()`). The key must never be:
- Printed to console or logs
- Written to any file
- Included in error messages
- Exposed in any way

**Enforcement:** Use `os.getenv("GEMINI_API_KEY")` only. No logging statements that could expose the key. The existing code already loads `.env` securely.

**Test:** Manual verification with `git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` before commit (Finish stage).

### G2: Preserve Existing Integration Points
Must not modify:
- The `@traceable` decorator (LangSmith integration)
- The function signature `call_gemini(message_text: str, system_instruction: str)`
- The `MODEL_NAME`, imports, or `GeminiAPIError` class
- Any file except `gemini_client.py` (and optional new test files)

**Enforcement:** Only implement the function body. Keep all existing code intact.

**Test:** Code review during Code Generation Plan stage. Automated via `test_it_sends_the_question_and_the_instruction()` which verifies MODEL_NAME is used.

### G3: Library Version Compatibility
Must use the library versions specified in `pyproject.toml` without modification. If a version seems incorrect, verify against PyPI documentation before changing.

**Enforcement:** No changes to `pyproject.toml` dependencies.

**Test:** Visual inspection during Code Generation Plan review.

## Testing Strategy

### Unit Tests (Automated)
All tests in `tests/test_module1.py` must pass:
- Run: `uv run pytest tests/test_module1.py`
- Expected: All tests pass (live test skipped without RUN_LIVE=1)
- 6 tests cover: response handling, token counts, call structure, duration, retry logic, max attempts

### Integration Test (CLI)
The `ask.py` command must successfully call Gemini and display token counts:
- Run: `uv run ask.py "What is FinnacleDesk?" --as E012`
- Expected: Prints a reply and usage section showing real token counts > 0

### System Validation
The `check.py` script must pass all checks:
- Run: `uv run check.py`
- Expected: All 7 checks pass, including the Gemini API check

### Live API Test (Manual)
After implementation, verify with real Gemini API:
- Run: `RUN_LIVE=1 uv run pytest tests/test_module1.py::test_live_gemini_answers`
- Expected: Real Gemini returns a response with actual token counts

## Success Criteria
The module is complete when:
1. ✓ `uv run pytest tests/test_module1.py` - all tests pass
2. ✓ `uv run ask.py "What is FinnacleDesk?" --as E012` - prints reply with token counts
3. ✓ `uv run check.py` - all checks pass
