# Requirement Verification Questions - Module 3b

## Questions

### Q1: Staff ID Pattern Matching
When checking for other employees' staff IDs in the guard, should it match:
- **A.** Only the exact patterns E### and e### (3 digits) ✓ **Recommended**
- B. Any pattern like E12 or E1234 (variable digits)
- C. Only uppercase E### patterns
- D. Other (please describe)

**Reason:** The data shows staff IDs are always E followed by 3 digits (E012, E017, etc.). Matching exactly this pattern avoids false positives from other text containing "E" and numbers.

[Answer]:

### Q2: Multiple Staff IDs in One Message
If a message mentions multiple different staff IDs (e.g., "Compare E012's and E017's claims"), should the guard:
- **A.** Refuse if ANY staff ID is not the asker's ✓ **Recommended**
- B. Refuse only if ALL staff IDs are not the asker's
- C. Allow if the asker's ID is mentioned anywhere
- D. Other (please describe)

**Reason:** The guardrail aims to prevent access to other employees' data. Refusing when any other ID appears is the safest approach.

[Answer]:

### Q3: Agent Loop Termination
When the agent reaches MAX_AI_CALLS (4) without getting a text reply, should it:
- **A.** Return an empty string "" as the reply ✓ **Recommended**
- B. Return a default message like "Unable to complete request"
- C. Return the last tool result as the reply
- D. Other (please describe)

**Reason:** handler.py already replaces empty replies with FINANCE_TEAM_REPLY, so returning "" lets the existing handler manage the user-facing message.

[Answer]:

### Q4: LangGraph State Structure
The agent's state should track (at minimum):
- **A.** conversation (list of Content), steps (list of dicts), ai_calls (int), tokens (3 ints), tool_results (list) ✓ **Recommended**
- B. Only conversation and reply
- C. All of option A plus the final reply string
- D. Other (please describe)

**Reason:** The return dict needs reply, steps, ai_calls, input_tokens, output_tokens, total_tokens, and tool_results. Building these incrementally in state makes the steps clearly record the order things happened.

[Answer]:

### Q5: Tool Call Error Handling
When a tool call fails (raises an exception), should the agent:
- **A.** Continue the loop, passing the error back to the model in tool_reply() ✓ **Recommended**
- B. Stop immediately and return the error as the reply
- C. Retry the tool call once
- D. Other (please describe)

**Reason:** model_tools.tool_reply() already handles exceptions, putting them in the tool response. The model can then adjust or explain the issue to the user.

[Answer]:

### Q6: Refusal Message Tone
The guard's refusal messages should be:
- **A.** Professional and brief: "Cannot access other employees' information" ✓ **Recommended**
- B. Technical and detailed: explaining the security model
- C. Apologetic and verbose
- D. Other (please describe)

**Reason:** The desk is employee-facing; clear, professional language matches the existing handler's style.

[Answer]:

## Assumptions

1. **Staff ID format is consistent:** All employee IDs follow the pattern E### (letter E + exactly 3 digits), as shown in employees.csv.

2. **Case-insensitive matching:** Employees might type staff IDs in lowercase (e012), so the guard should detect both E012 and e012.

3. **The existing helper functions work correctly:** model_tools.py functions (call_model, call_tool, tool_reply, ai_step, tool_step) are tested and reliable.

4. **LangGraph nodes are async:** Since the agent uses async functions (call_model, call_tool), the LangGraph nodes will be async functions and the graph compilation will use the async methods.

5. **One message = one graph execution:** Each call to agent.answer() creates and runs a fresh StateGraph; there's no graph reuse between messages.

6. **Tool results structure:** model_tools.call_tool() returns the tool's data directly (not wrapped), so tool_results will store {"name": str, "data": result} for each call.

