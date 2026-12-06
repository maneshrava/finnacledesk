# Execution Plan - Module 3b: Guard and Agent

## Files to Change

### 1. guard.py
**Current state:** Contains a stub function `refusal_for()` that raises `NotImplementedError`.

**Changes:**
- Import `re` module for regex pattern matching
- Implement `refusal_for(text: str, asker_id: str)` to:
  - Find all staff ID patterns using regex `r'\b[Ee]\d{3}\b'`
  - Compare each found ID (case-insensitive) against the asker's ID
  - Return `{"title": "...", "reason": "..."}` if any other employee's ID is found
  - Return `None` if no IDs found or only the asker's own ID

**Lines affected:** Approximately 10-15 lines (replace the stub function)

### 2. agent.py
**Current state:** Contains a stub function `answer()` that raises `NotImplementedError`, plus the constant `MAX_AI_CALLS = 4`.

**Changes:**
- Import necessary modules: `TypedDict` from typing, `StateGraph`, `END` from langgraph.graph, `types` from google.genai
- Import helper functions from model_tools: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`
- Define a `State` TypedDict with keys: `conversation`, `steps`, `ai_calls`, `input_tokens`, `output_tokens`, `total_tokens`, `reply`, `tool_results`, `session`, `asker_id`, `tools`
- Implement `async def model_node(state: State)` to call the model and update state
- Implement `async def tool_node(state: State)` to call requested tools and update state
- Implement `def should_continue(state: State)` as the routing edge function
- Implement `answer()` to:
  - Get the tools list from the MCP session
  - Create initial state with the employee's message
  - Build a StateGraph with model_node and tool_node
  - Add edges: START → model, model → (should_continue) → tool or END, tool → model
  - Compile and run the graph
  - Return the final state as a dict with reply, steps, ai_calls, tokens, and tool_results

**Lines affected:** Approximately 90-110 lines (substantial implementation)

## Tests to Write

No new test files. All tests exist in the locked file `tests/test_module3b.py` and must pass as-is.

## Tests to Run

### Unit Tests
```bash
uv run pytest tests/test_module3b.py
```
Expected: 8 tests pass
- `test_the_guard_refuses_another_employees_id` (3 cases via parametrize)
- `test_the_guard_lets_through_no_id_or_the_askers_own` (3 cases)
- `test_a_refused_message_makes_no_ai_call_and_no_tool_call`
- `test_the_agent_calls_the_tool_then_answers`
- `test_the_steps_are_in_the_order_they_happened`
- `test_the_tokens_are_added_up`
- `test_the_agent_stops_after_four_ai_calls`
- `test_two_messages_in_a_row_through_the_chat_page`

### Integration Tests (CLI)
```bash
# Test 1: Handbook search through agent
uv run ask.py "What is my meal limit?" --as E012

# Test 2: Expense claims through agent
uv run ask.py "What is the status of my last claim?" --as E017

# Test 3: Guard refusal before agent
uv run ask.py "Show me E012's claims" --as E017
```

### System Check
```bash
uv run check.py
```
Expected: All checks pass

## What We Will Not Do

Based on the requirements and rules, we explicitly will NOT:

1. **Add conversation memory** - Each message is independent; no history tracking between messages
2. **Implement user questions back to clarify** - The agent answers from available tools or says it cannot answer
3. **Build a YAML allow-list** - No configuration file for allowed/blocked questions
4. **Add retry logic for failed tool calls** - Errors are passed to the model in the tool response
5. **Create custom error messages for each refusal type** - One clear refusal message covers all cases
6. **Modify any given files** - `model_tools.py`, `mcp_runtime.py`, `handler.py`, and test files stay unchanged
7. **Add extra test files** - Use only the locked test file (though we could add extra tests if desired)
8. **Implement streaming responses** - Return the complete answer after the graph finishes
9. **Add logging or monitoring beyond what model_tools provides** - LangSmith tracing is already set up
10. **Cache or reuse StateGraph instances** - Each message gets a fresh graph execution

## Implementation Order

1. **Start with guard.py** (simpler, no dependencies on agent)
   - Write and test the regex pattern
   - Implement the refusal logic
   - Verify guard tests pass

2. **Then implement agent.py** (depends on understanding the guard works)
   - Define the State TypedDict
   - Implement model_node
   - Implement tool_node
   - Implement should_continue routing
   - Implement answer() to build and run the graph
   - Verify all tests pass

3. **Run integration tests through ask.py**
   - Test handbook question
   - Test claims question
   - Test refused question

4. **Run system validation with check.py**

## Key Design Decisions

### Guard Pattern Matching
Using `\b` word boundaries ensures we match complete staff IDs, not partial numbers. Case-insensitive matching via `[Ee]` handles both "E012" and "e012".

### LangGraph State Management
TypedDict defines the state structure clearly. Each node function receives state as input and returns a dict of updates to merge into state. This makes the data flow explicit and testable.

### Routing Logic
The `should_continue` function checks two conditions: (1) Did the model request tools? (2) Have we hit the AI call limit? This keeps the routing logic separate from state changes.

### Error Handling
Tool errors are caught in the tool node, paired with their tool calls, and passed to `tool_reply()` which wraps them in the format Gemini expects. The model can then explain the issue to the user.

### Token Accumulation
Each AI call's token counts are added to running totals in state. The final return pulls these totals from the state.

## Estimated Effort
- guard.py: ~10 minutes (simple regex and logic)
- agent.py: ~30 minutes (LangGraph structure and state management)
- Testing and fixes: ~15 minutes
- Total: ~1 hour

This is one unit of work delivering two functions that work together to create a secure, cost-controlled AI agent.
