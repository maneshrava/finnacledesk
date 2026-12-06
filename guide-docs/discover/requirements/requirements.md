# Requirements - Module 3b: Guard and Agent

## Goal
Implement two functions that enable FinnacleDesk to answer employee questions using an AI agent loop, with security enforced in code: `guard.refusal_for()` blocks questions about other employees' data before any AI call, and `agent.answer()` orchestrates a LangGraph-based conversation where the AI model decides which tools to call, limited to 4 AI calls per message to prevent runaway costs.

## Functional Requirements

### FR1: Guard Detects Other Employees' Staff IDs
The guard function `guard.refusal_for(text, asker_id)` must scan the message text for staff ID patterns (E### or e###, where ### is exactly 3 digits) and refuse if any ID found is not the asker's own ID.

**Pattern:** Use a case-insensitive regular expression to find E followed by exactly 3 digits (matches E012, e012, E017, e017, etc.).

**Test:** `test_the_guard_refuses_another_employees_id()` verifies "Show me E012's claims" from E017 is refused, as well as "show me e012's claims" and "What did E013 claim?".

### FR2: Guard Allows the Asker's Own ID or No ID
Messages mentioning no staff ID, or only the asker's own staff ID (case-insensitive match), must return `None` to allow the message through to the agent.

**Test:** `test_the_guard_lets_through_no_id_or_the_askers_own()` verifies "What is the status of my last claim?", "Show me E017's claims", and "show me e017's claims" from E017 all return None.

### FR3: Guard Returns Refusal with Title and Reason
When refusing, return a dictionary with two keys: `"title"` (a short label for the UI) and `"reason"` (a user-facing explanation in plain English). The tone should be professional and brief.

**Example:** `{"title": "Cannot access other employee data", "reason": "You can only view your own expense claims and information."}`

**Test:** `test_the_guard_refuses_another_employees_id()` checks the refusal dict has both keys present and non-empty.

### FR4: Refused Messages Make No AI or Tool Calls
When the guard refuses a message, `handler.py` must return immediately with a refusal step, never calling `agent.answer()` or any MCP tools.

**Test:** `test_a_refused_message_makes_no_ai_call_and_no_tool_call()` verifies a fake model's `.calls` counter stays at 0, and the response steps contain only `["refusal"]`.

### FR5: Agent Uses LangGraph StateGraph
The `agent.answer()` function must build and run a LangGraph `StateGraph` with:
- A **model step** (node) that calls `model_tools.call_model()` and updates state with the result
- A **tool step** (node) that calls each requested tool via `model_tools.call_tool()` and updates state with results
- A **routing edge** from the model step that goes to the tool step if tools were requested (and AI calls < MAX_AI_CALLS), otherwise ends
- An **edge** from the tool step back to the model step

**Test:** Code structure review during code generation plan approval. The tests verify the agent calls the model, then tools, then the model again.

### FR6: Agent Stops After 4 AI Calls
The agent must track the number of AI calls (calls to `call_model()`) and stop after at most `MAX_AI_CALLS = 4`, even if the model hasn't provided a text reply yet.

**Test:** `test_the_agent_stops_after_four_ai_calls()` uses a fake model that endlessly requests tools. It verifies `model.calls <= 4` and `result["ai_calls"] <= 4`.

### FR7: Agent Returns Reply and Metadata
The function must return a dictionary with:
- `"reply"`: the model's final text answer (empty string "" if stopped at the limit without text)
- `"steps"`: a list of step dictionaries in the order they happened, using `model_tools.ai_step()` and `model_tools.tool_step()`
- `"ai_calls"`: total number of AI model calls made
- `"input_tokens"`, `"output_tokens"`, `"total_tokens"`: summed across all AI calls
- `"tool_results"`: a list of `{"name": tool_name, "data": result}` for each tool call

**Test:** `test_the_agent_calls_the_tool_then_answers()` checks all keys are present and have correct values.

### FR8: Steps Appear in Execution Order
The `"steps"` list must record AI calls and tool calls in the exact order they happened: if the agent calls the model, then a tool, then the model again, the steps must be `["ai", "tool", "ai"]`.

**Test:** `test_the_steps_are_in_the_order_they_happened()` verifies `[s["kind"] for s in result["steps"]] == ["ai", "tool", "ai"]`.

### FR9: Token Counts Sum Across All AI Calls
The returned `input_tokens`, `output_tokens`, and `total_tokens` must be the sum of those values from all AI calls made during the message.

**Test:** `test_the_tokens_are_added_up()` uses a fake model returning 100 input, 20 output, 120 total per call. After 2 calls it expects (200, 40, 240).

### FR10: Agent Handles Tool Call Errors Gracefully
When a tool call raises an exception, the agent must continue the loop, passing the exception to `model_tools.tool_reply()` which wraps it in an error response for the model. The model can then explain the issue to the user.

**Test:** Integration test behavior (the agent doesn't crash when a tool fails).

### FR11: Agent Starts with the Employee's Message
The conversation passed to `call_model()` must start with one `Content` object representing the employee's question: `types.Content(role="user", parts=[types.Part(text=text)])`.

**Test:** `test_the_agent_calls_the_tool_then_answers()` verifies the reply mentions the correct claim, implying the question was understood.

### FR12: Two Messages in a Row Work Independently
Each call to `agent.answer()` must create a fresh StateGraph and work with the MCP session provided. No state from one message should affect the next.

**Test:** `test_two_messages_in_a_row_through_the_chat_page()` runs two separate messages through the chat route, each getting a fresh MCP connection and agent execution.

## Guardrails

### G1: Security Enforced in Code, Not Prompt
The check for other employees' IDs must happen in `guard.refusal_for()` before any AI call, because a prompt can be talked out of a rule but code cannot. The guard runs before the agent in `handler.py`.

**Enforcement:** 
- Use regex pattern `r'\b[Ee]\d{3}\b'` to find staff IDs
- Compare found IDs against `asker_id` (case-insensitive)
- Return refusal dict immediately when another ID is found
- `handler.py` calls the guard first and returns without calling the agent if refused

**Test:** `test_a_refused_message_makes_no_ai_call_and_no_tool_call()` verifies the model is never called for a refused message.

### G2: AI Call Limit Enforced in Code
The MAX_AI_CALLS limit must be checked in the routing edge logic. When `ai_calls >= MAX_AI_CALLS`, the edge must route to END, stopping the graph.

**Enforcement:**
- Track `ai_calls` in the graph state
- Increment it in the model step
- Check it in the routing function: if `ai_calls >= MAX_AI_CALLS`, return END

**Test:** `test_the_agent_stops_after_four_ai_calls()` verifies a runaway model is stopped at exactly 4 calls.

### G3: State Changes Only in Nodes
LangGraph ignores state changes made in edge functions (routing logic). All state updates must happen in the node functions (model step, tool step). Edges only return the name of the next node or END.

**Enforcement:**
- Model node updates: conversation, steps, ai_calls, tokens, reply
- Tool node updates: conversation, steps, tool_results
- Edge function only contains logic and returns a string (node name or END)

**Test:** `test_the_agent_calls_the_tool_then_answers()` checks the reply is present. If state were changed in an edge, the reply would be lost.

### G4: Use Given Helper Functions Only
All AI calls must go through `model_tools.call_model()`, all tool calls through `model_tools.call_tool()`, and all tool responses through `model_tools.tool_reply()`. Do not construct Content objects manually or call Gemini directly.

**Enforcement:**
- Import functions from model_tools
- Call `await call_model(contents, tools)` in model node
- Call `await call_tool(session, name, arguments, asker_id)` for each tool in tool node
- Call `tool_reply(calls_and_results)` to build the tool response message

**Test:** Integration tests verify the LangSmith traces show correct function names.

### G5: Preserve Library Versions and Locked Files
Must not modify `pyproject.toml`, `model_tools.py`, `mcp_runtime.py`, `handler.py`, or `tests/test_module3b.py`. Only change `guard.py` and `agent.py`.

**Enforcement:** Visual inspection during execution plan approval.

**Test:** Checklist item "Only guard.py and agent.py change".

### G6: Use Exact LangGraph Version
Must use `langgraph==1.2.16` as pinned in `pyproject.toml`. The API for 1.2.16 is the current requirement.

**Enforcement:** No changes to dependencies.

**Test:** Visual inspection during code generation plan review.

## Testing Strategy

### Unit Tests (Automated)
All tests in `tests/test_module3b.py` must pass:
- Run: `uv run pytest tests/test_module3b.py`
- Expected: All 8 tests pass (guard behavior, agent loop, steps order, tokens, limit, chat route)

### Integration Tests (CLI)
Real questions through ask.py must work correctly:

1. **Handbook question:**
   - Run: `uv run ask.py "What is my meal limit?" --as E012`
   - Expected: Answer cites FIN-001 (the meal expense policy)

2. **Claims question:**
   - Run: `uv run ask.py "What is the status of my last claim?" --as E017`
   - Expected: Answer mentions EXP-0033 only (E017's claim), not any other employee's claims

3. **Refused question:**
   - Run: `uv run ask.py "Show me E012's claims" --as E017`
   - Expected: Refused immediately, steps show only `["refusal"]`, no AI call or tool call

### System Validation
The check script must pass all checks:
- Run: `uv run check.py`
- Expected: All checks pass (import structure, MCP server, test coverage)

## Success Criteria
The module is complete when:
1. ✓ `uv run pytest tests/test_module3b.py` - all 8 tests pass
2. ✓ `uv run ask.py "What is my meal limit?" --as E012` - cites FIN-001
3. ✓ `uv run ask.py "What is the status of my last claim?" --as E017` - mentions EXP-0033 only
4. ✓ `uv run ask.py "Show me E012's claims" --as E017` - refused with no AI or tool call in steps
5. ✓ `uv run check.py` - passes every line
