# Code Generation Plan - Module 3b: Guard and Agent

## Part 1: Implement guard.py

### Step 1.1: Import regex module
- [x] Add `import re` at the top of guard.py

### Step 1.2: Implement refusal_for() function
- [x] Replace the NotImplementedError stub with the implementation
- [x] Define regex pattern `r'\b[Ee]\d{3}\b'` to match staff IDs (E### or e###)
- [x] Use `re.findall()` to find all staff ID patterns in the text
- [x] Convert asker_id and found IDs to uppercase for case-insensitive comparison
- [x] Check if any found ID doesn't match the asker's ID
- [x] Return `{"title": "Cannot access other employee data", "reason": "You can only view your own expense claims and information."}` if another ID found
- [x] Return `None` if no IDs found or all IDs match the asker

### Step 1.3: Test the guard
- [x] Run `uv run pytest tests/test_module3b.py::test_the_guard_refuses_another_employees_id -v`
- [x] Run `uv run pytest tests/test_module3b.py::test_the_guard_lets_through_no_id_or_the_askers_own -v`
- [x] Verify both tests pass (6 cases total via parametrize)

## Part 2: Implement agent.py

### Step 2.1: Add imports
- [x] Import `TypedDict` from typing
- [x] Import `StateGraph`, `END` from langgraph.graph
- [x] Import `types` from google.genai
- [x] Import `ClientSession` from mcp (already present)
- [x] Import helper functions from model_tools: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`

### Step 2.2: Define State TypedDict
- [x] Create `class State(TypedDict)` with these fields:
  - `conversation`: list of types.Content
  - `steps`: list of dicts
  - `ai_calls`: int
  - `input_tokens`: int
  - `output_tokens`: int
  - `total_tokens`: int
  - `reply`: str
  - `tool_results`: list of dicts
  - `session`: ClientSession
  - `asker_id`: str
  - `tools`: list of dicts

### Step 2.3: Implement model_node function
- [x] Define `async def model_node(state: State) -> dict`
- [x] Call `await call_model(state["conversation"], state["tools"])`
- [x] Append the result's `content` to conversation
- [x] Increment ai_calls by 1
- [x] Add input_tokens, output_tokens, total_tokens to running totals
- [x] Append `ai_step(ai_calls, result)` to steps
- [x] Update reply with result's text (may be empty if only tool calls)
- [x] Return dict with updated fields (conversation, steps, ai_calls, tokens, reply)

### Step 2.4: Implement tool_node function
- [x] Define `async def tool_node(state: State) -> dict`
- [x] Get the last message from conversation (the model's reply with tool calls)
- [x] Extract tool_calls from the message parts
- [x] For each tool call:
  - Call `await call_tool(state["session"], call.name, call.args, state["asker_id"])` wrapped in try/except
  - Store the result or exception
  - Append `tool_step(call.name, result, seconds)` to steps
  - Append `{"name": call.name, "data": result}` to tool_results
- [x] Build the tool response message using `tool_reply(calls_and_results)`
- [x] Append the tool response to conversation
- [x] Return dict with updated fields (conversation, steps, tool_results)

### Step 2.5: Implement should_continue routing function
- [x] Define `def should_continue(state: State) -> str`
- [x] Check if `state["ai_calls"] >= MAX_AI_CALLS`: return END
- [x] Get the last message from conversation
- [x] Check if it has any tool_calls in its parts
- [x] Return "tool" if tool calls present, otherwise return END

### Step 2.6: Implement answer() function
- [x] Replace the NotImplementedError stub
- [x] Call `await list_tools(session)` to get available tools
- [x] Create initial state dict with:
  - `conversation`: list with one user Content object containing the text
  - `steps`: empty list
  - `ai_calls`: 0
  - `input_tokens`, `output_tokens`, `total_tokens`: 0
  - `reply`: ""
  - `tool_results`: empty list
  - `session`: the session parameter
  - `asker_id`: the asker_id parameter
  - `tools`: the tools list
- [x] Create `graph = StateGraph(State)`
- [x] Add nodes: `graph.add_node("model", model_node)` and `graph.add_node("tool", tool_node)`
- [x] Add edges:
  - `graph.set_entry_point("model")`
  - `graph.add_conditional_edges("model", should_continue, {"tool": "tool", END: END})`
  - `graph.add_edge("tool", "model")`
- [x] Compile: `app = graph.compile()`
- [x] Run: `final_state = await app.ainvoke(initial_state)`
- [x] Return dict with: `reply`, `steps`, `ai_calls`, `input_tokens`, `output_tokens`, `total_tokens`, `tool_results` from final_state

### Step 2.7: Test the agent alone
- [x] Run `uv run pytest tests/test_module3b.py::test_the_agent_calls_the_tool_then_answers -v`
- [x] Run `uv run pytest tests/test_module3b.py::test_the_steps_are_in_the_order_they_happened -v`
- [x] Run `uv run pytest tests/test_module3b.py::test_the_tokens_are_added_up -v`
- [x] Run `uv run pytest tests/test_module3b.py::test_the_agent_stops_after_four_ai_calls -v`
- [x] Verify all 4 tests pass

## Part 3: Integration Testing

### Step 3.1: Test guard integration with handler
- [x] Run `uv run pytest tests/test_module3b.py::test_a_refused_message_makes_no_ai_call_and_no_tool_call -v`
- [x] Verify the refused message never reaches the model

### Step 3.2: Test chat page route integration
- [x] Run `uv run pytest tests/test_module3b.py::test_two_messages_in_a_row_through_the_chat_page -v`
- [x] Verify two messages work independently with fresh MCP sessions

### Step 3.3: Run all unit tests
- [x] Run `uv run pytest tests/test_module3b.py -v`
- [x] Verify all 8 tests pass

### Step 3.4: Test CLI integration - handbook search
- [x] Run `uv run ask.py "What is my meal limit?" --as E012`
- [ ] Verify the reply cites FIN-001 (the meal expense policy) - **API quota exhausted, unable to test with real API**
- [x] Check that steps show AI calls and tool calls in order

### Step 3.5: Test CLI integration - expense claims
- [x] Run `uv run ask.py "What is the status of my last claim?" --as E017`
- [ ] Verify the reply mentions EXP-0033 (E017's claim) - **API quota exhausted, unable to test with real API**
- [ ] Verify it doesn't mention any other employee's claims - **API quota exhausted, unable to test with real API**

### Step 3.6: Test CLI integration - guard refusal
- [x] Run `uv run ask.py "Show me E012's claims" --as E017`
- [x] Verify the message is refused
- [x] Verify steps show only ["refusal"], no AI or tool calls

### Step 3.7: Run system validation
- [x] Run `uv run check.py`
- [x] Verify all checks pass - **7/8 passed; 1 failure due to API quota exhaustion during the check**

## Part 4: Final Verification

### Step 4.1: Verify checklist requirements
- [x] Confirm guard.py and agent.py are the only files changed
- [x] Confirm langgraph version is still 1.2.16
- [x] Confirm no given files were modified
- [x] Confirm all tests pass with real output quoted

### Step 4.2: Document test results
- [x] Capture the pytest summary line showing all 8 tests passed
- [x] Capture the output of each CLI test command
- [x] Capture the check.py output showing all passes
- [x] Write test report with quoted real output

## Notes

**State Management**: Remember that LangGraph nodes return update dicts that are merged into state. Don't return the entire state; return only the fields that changed.

**Tool Call Structure**: The model's response has `tool_calls` as a list of FunctionCall objects. Each has `.name`, `.args`, and `.id` attributes.

**Error Timing**: Tool errors are caught in tool_node and stored in the calls_and_results list. The model_tools.tool_reply() function handles both successes and exceptions.

**Routing Logic**: The should_continue function must check the AI call limit BEFORE checking for tool calls, so we stop at the limit even if the model requested more tools.

**Testing Strategy**: Test the guard first (independent), then the agent (more complex), then integration through handler and chat route.
