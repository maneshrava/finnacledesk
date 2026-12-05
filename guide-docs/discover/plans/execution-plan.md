# Execution Plan - Module 1: Gemini API Call

## Overview
Implement the body of `call_gemini()` function in `gemini_client.py` to call Gemini with retry logic and return accurate token counts. This is a single, focused change to one function in one file.

## Files to Modify

### 1. `gemini_client.py`
**What changes:** Fill in the body of the `call_gemini()` function (currently raises NotImplementedError)

**Why:** This is the only piece missing. Everything else (imports, MODEL_NAME, GeminiAPIError, @traceable decorator, handler integration) is already in place and working.

**How:** 
- Add a retry decorator using tenacity's `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))`
- Create an inner function that makes the actual Gemini call
- Measure total duration including retries using `time.time()`
- Extract and map token counts from response
- Handle exceptions by raising GeminiAPIError after retries exhausted

**Lines affected:** Lines 36-54 (the function body only)

## Files Not Changed

The following files are given and must remain unchanged:
- `handler.py` - message handler that calls `call_gemini()`
- `main.py` - FastAPI server
- `ask.py` - CLI command
- `check.py` - validation script
- `ui/` - chat interface
- `tests/test_module1.py` - locked test file
- `pyproject.toml` - dependency versions
- `.env` - API keys

## Tests to Run

### 1. Unit Tests
**Command:** `uv run pytest tests/test_module1.py`

**Expected:** All 6 tests pass (7th test marked `@pytest.mark.live` is skipped)

**Tests verify:**
- Response text is returned correctly
- Token counts are accurate and use correct field names
- Call parameters (model, contents, system_instruction) are sent properly
- Duration is measured and returned
- Failures trigger retry (1 failure + 1 success = 2 calls)
- Exactly 3 attempts made before giving up

### 2. CLI Integration Test
**Command:** `uv run ask.py "What is FinnacleDesk?" --as E012`

**Expected:** 
- Prints Gemini's reply
- Shows usage section with real token counts (input_tokens, output_tokens, total_tokens all > 0)
- No errors

### 3. System Validation
**Command:** `uv run check.py`

**Expected:** All 7 checks pass:
- Environment settings
- Chat page (GET /)
- Employees endpoint
- Chat endpoint (POST /api/chat)
- Gemini API
- LangSmith tracing
- Handler function

### 4. Optional Live Test
**Command:** `RUN_LIVE=1 uv run pytest tests/test_module1.py::test_live_gemini_answers`

**Expected:** Calls real Gemini API and verifies response with actual tokens

## What We Will NOT Do

**No changes to:**
- Handler logic or error messages
- API endpoints or routes
- Test files (except optionally adding new test file for extra coverage)
- Dependency versions
- Environment configuration
- UI components
- Logging configuration (we'll use the existing logger if needed)

**No additions of:**
- Caching layer
- Request validation beyond what Gemini provides
- Alternative retry strategies
- Fallback models
- Response streaming
- Conversation history handling (Module 1 is single-turn only)

**Scope boundary:** This module implements only the Gemini call with retry logic. Future modules may add conversation history, image support, or other features.

## Work Estimate
This is one small unit of work:
- **1 function body** to implement (~20-30 lines of code)
- **3 test commands** to run for verification
- **Implementation time:** 10-15 minutes
- **Testing time:** 5 minutes

Total: One focused coding session.

## Dependencies and Risks

**Dependencies already satisfied:**
- `google-genai` library installed
- `tenacity` library installed
- API key in `.env`
- LangSmith configured
- Tests and infrastructure in place

**Risks:**
- None significant. The fake client in tests allows development without API calls, and all integration points are already defined.

## Success Criteria
Implementation is complete when all three test commands pass with real output showing:
1. Pytest: all tests passed
2. ask.py: reply printed with token counts > 0
3. check.py: all checks PASS
