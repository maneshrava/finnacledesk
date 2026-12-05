# Requirements Verification Questions - Module 1

## Question 1: Retry behavior when Gemini returns errors
When Gemini returns an error (like 503 overload), should the retry decorator apply to all exceptions or only specific ones?

**A.** Retry on any exception from Gemini (RuntimeError, network errors, etc.)  
**B.** Retry only on HTTP 5xx status errors (server overload)  
**C.** Retry on all exceptions except authentication errors (4xx)  
**D.** Other (please describe)

**Recommended:** A - The tests show RuntimeError being retried, and real-world usage suggests we should retry transient failures broadly.

[Answer]: A

---

## Question 2: Return value when Gemini response has no text
If Gemini returns a response object but `response.text` is empty or None, what should `call_gemini()` return?

**A.** Return empty string "" for the reply field  
**B.** Raise GeminiAPIError because no answer was generated  
**C.** Retry the call (counts toward the 3 attempts)  
**D.** Other (please describe)

**Recommended:** A - The docstring says `reply: the answer's text ("" if there is none)`, so return empty string and let the handler decide how to present it.

[Answer]: A

---

## Question 3: Duration measurement with retries
When a call fails and retries, should the `duration` field include all retry attempts or only the successful call?

**A.** Include total time for all attempts (failures + success)  
**B.** Only time the successful call  
**C.** Time the first attempt only  
**D.** Other (please describe)

**Recommended:** A - The docstring says "the seconds the call took, including any retries", so measure the full elapsed time.

[Answer]: A

---

## Question 4: Error message format for GeminiAPIError
What should the error message say when all 3 attempts fail?

**A.** A technical message like "Gemini API failed after 3 attempts"  
**B.** Include the last exception's message in the error  
**C.** A simple message like "AI service temporarily unavailable"  
**D.** Other (please describe)

**Recommended:** C - handler.py converts it to a friendly user message anyway, so keep it simple and professional.

[Answer]: C

---

## Question 5: Exponential backoff parameters
The task specifies `wait_exponential(multiplier=1, min=1, max=4)`. Should we use these exact values?

**A.** Yes, use exactly: multiplier=1, min=1, max=4  
**B.** Adjust for faster retries (min=0.5, max=2)  
**C.** Adjust for slower retries (min=2, max=8)  
**D.** Other (please describe)

**Recommended:** A - The task explicitly provides these values, and they result in waits of approximately 1s, 2s, 4s which is reasonable for API retries.

[Answer]: A

---

## Question 6: Token count field names
The response has `usage_metadata` with `prompt_token_count`, `candidates_token_count`, `total_token_count`. Should we map these to different names in our return dict?

**A.** Map to: input_tokens, output_tokens, total_tokens (matches handler.py expectations)  
**B.** Use Gemini's exact names: prompt_token_count, candidates_token_count, total_token_count  
**C.** Use abbreviated names: input, output, total  
**D.** Other (please describe)

**Recommended:** A - Looking at handler.py lines 59-61, it expects `tokens["input_tokens"]`, `tokens["output_tokens"]`, `tokens["total_tokens"]`.

[Answer]: B

---

## Assumptions

Based on the existing code and task requirements, I'm making these assumptions:

1. **API key security:** The key is already in `.env` and loaded by `load_dotenv()` at the top of gemini_client.py, so we just read it with `os.getenv("GEMINI_API_KEY")`.

2. **LangSmith integration:** The `@traceable` decorator is already configured and working. We just need to return a dict with `usage_metadata` as a key, and LangSmith will read it.

3. **Testing approach:** The fake client in the tests simulates the real Gemini response structure (SimpleNamespace with `.text` and `.usage_metadata`), so our code should work with both.

4. **Logger usage:** The existing logger at the top of gemini_client.py can be used to log retry attempts and errors for debugging.

5. **Model availability:** The MODEL_NAME `"gemini-3.5-flash-lite"` is a valid model identifier for the google-genai library.

Are these assumptions correct, or would you like me to adjust any of them?
