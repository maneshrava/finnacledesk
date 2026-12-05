# Code Generation Plan - Module 1: Gemini API Call

## Overview
Implement the `call_gemini()` function body in `gemini_client.py` following the structure: measure duration, create a retry-decorated inner function, make the Gemini call, extract token counts, handle errors.

## Implementation Steps

### Step 1: Set up duration measurement
- [x] Record start time using `time.time()` at the beginning of the function
- [x] This captures total time including all retry attempts

**Why:** The duration field must include retries (FR3), so we measure wall-clock time from start to finish.

---

### Step 2: Define the retry-decorated inner function
- [x] Create inner function `_make_call()` that performs the actual Gemini API call
- [x] Decorate it with `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))`
- [x] This function will raise exceptions on failure, letting tenacity handle retries

**Why:** Tenacity's retry decorator automatically handles the retry logic (3 attempts, exponential backoff) without manual loop code. Using an inner function keeps the outer function's signature clean and allows us to measure total duration.

---

### Step 3: Implement the Gemini API call inside the inner function
- [x] Create the Gemini client: `client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] Call the API: `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=types.GenerateContentConfig(system_instruction=system_instruction))`
- [x] Return the response object

**Why:** This follows the exact call structure specified in the requirements and task rules (FR1). The inner function returns the response so we can extract data in the outer function.

---

### Step 4: Extract response text safely
- [x] After calling the inner function, get the response
- [x] Extract text using `response.text` with a fallback to empty string if None
- [x] Store in a variable: `reply = response.text or ""`

**Why:** Gemini might return a response with no text in some cases. We handle this gracefully per FR1 (return "" if there is none).

---

### Step 5: Extract and map token counts
- [x] Read the usage metadata from the response: `usage = response.usage_metadata`
- [x] Map Gemini's field names to handler.py's expected names:
  ```python
  usage_metadata = {
      "input_tokens": usage.prompt_token_count,
      "output_tokens": usage.candidates_token_count,
      "total_tokens": usage.total_token_count
  }
  ```

**Why:** Handler.py expects `input_tokens`, `output_tokens`, `total_tokens` (FR2). We read actual counts from Gemini's response, never estimate them.

---

### Step 6: Calculate total duration
- [x] Record end time: `end_time = time.time()`
- [x] Calculate duration: `duration = end_time - start_time`

**Why:** This captures the full elapsed time including any retry waits (FR3).

---

### Step 7: Return the result dict
- [x] Return a dict with the three required fields:
  ```python
  return {
      "reply": reply,
      "usage_metadata": usage_metadata,
      "duration": duration
  }
  ```

**Why:** This matches the structure expected by handler.py and the tests (FR6).

---

### Step 8: Wrap the inner function call in try-except
- [x] Call the inner function inside a try block: `response = _make_call()`
- [x] Catch all exceptions after retries exhausted: `except Exception as e:`
- [x] Raise `GeminiAPIError("AI service temporarily unavailable")`

**Why:** After 3 failed attempts, tenacity raises the last exception. We catch it and convert to GeminiAPIError with a clean message (FR5). Handler.py converts this to a user-friendly response.

---

### Step 9: Optional - Add logging for observability
- [x] Log retry attempts using the existing logger (optional, for debugging)
- [x] Log final success or failure
- [x] Never log the API key

**Why:** Helps with debugging during development. The existing logger is already configured. This is optional since tests don't verify logging.

**Implementation note:** Added error logging in the exception handler to help with debugging.

---

## Technical Details

**Retry configuration:**
```python
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))
```
- First attempt: immediate
- After 1st failure: wait ~1 second
- After 2nd failure: wait ~2 seconds
- After 3rd failure: raise exception

**Imports already available:**
- `time` - for duration measurement
- `tenacity.retry, stop_after_attempt, wait_exponential` - for retry logic
- `genai, types` - for Gemini API
- `os` - for reading environment variable
- `logging, logger` - for optional logging

**Function structure:**
```python
def call_gemini(message_text: str, system_instruction: str) -> dict:
    start_time = time.time()
    
    @retry(...)
    def _make_call():
        # Create client and call API
        # Return response
    
    try:
        response = _make_call()
        # Extract text and tokens
        # Calculate duration
        # Return dict
    except Exception:
        # Raise GeminiAPIError
```

## Verification Checklist

After implementation:
- [ ] Code uses exact API call structure from requirements
- [ ] Retry decorator has correct parameters: `stop_after_attempt(3)`, `wait_exponential(multiplier=1, min=1, max=4)`
- [ ] Token counts are mapped to `input_tokens`, `output_tokens`, `total_tokens`
- [ ] No changes to `@traceable` decorator, function signature, or other parts of the file
- [ ] No API key exposure in code
- [ ] Ready to run tests

## Code Generation Checklist Items (from Module 1 checklist)

**Checklist Item 1:** "The call uses `genai.Client(...).models.generate_content(model=MODEL_NAME, contents=..., config=types.GenerateContentConfig(system_instruction=...))`."
- **Covered in:** Step 3

**Checklist Item 2:** "The retry allows 3 attempts in all, with a growing wait (for example tenacity's `stop_after_attempt(3)` and `wait_exponential`)."
- **Covered in:** Step 2

**Checklist Item 3:** "The given `@traceable` line above `call_gemini()` stays as it is, so LangSmith shows the tokens and cost."
- **Covered in:** No changes to existing code (noted in Step 7 and verification checklist)
