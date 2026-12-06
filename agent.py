"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import time
from typing import TypedDict

from google.genai import types
from langgraph.graph import END, StateGraph
from mcp import ClientSession

from model_tools import ai_step, call_model, call_tool, list_tools, tool_reply, tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class State(TypedDict):
    """The agent's state during one message."""
    conversation: list[types.Content]
    steps: list[dict]
    ai_calls: int
    input_tokens: int
    output_tokens: int
    total_tokens: int
    reply: str
    tool_results: list[dict]
    session: ClientSession
    asker_id: str
    tools: list[dict]


async def model_node(state: State) -> dict:
    """Call the AI model with the conversation and tools."""
    result = await call_model(state["conversation"], state["tools"])
    
    # Update conversation with the model's reply
    conversation = state["conversation"] + [result["content"]]
    
    # Increment AI call counter
    ai_calls = state["ai_calls"] + 1
    
    # Add tokens to running totals
    input_tokens = state["input_tokens"] + result["usage_metadata"]["input_tokens"]
    output_tokens = state["output_tokens"] + result["usage_metadata"]["output_tokens"]
    total_tokens = state["total_tokens"] + result["usage_metadata"]["total_tokens"]
    
    # Add AI step to steps list
    steps = state["steps"] + [ai_step(ai_calls, result)]
    
    # Update reply (may be empty if only tool calls)
    reply = result["text"]
    
    return {
        "conversation": conversation,
        "steps": steps,
        "ai_calls": ai_calls,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": total_tokens,
        "reply": reply,
    }


async def tool_node(state: State) -> dict:
    """Call the requested tools and return their results."""
    # Get the last message (the model's reply with tool calls)
    last_message = state["conversation"][-1]
    
    # Extract tool calls from the message
    tool_calls = [part.function_call for part in last_message.parts if part.function_call]
    
    # Call each tool
    calls_and_results = []
    tool_results = list(state["tool_results"])
    steps = list(state["steps"])
    
    for call in tool_calls:
        start = time.time()
        try:
            result = await call_tool(state["session"], call.name, call.args, state["asker_id"])
            calls_and_results.append((call, result))
            tool_results.append({"name": call.name, "data": result})
            steps.append(tool_step(call.name, result, time.time() - start))
        except Exception as e:
            calls_and_results.append((call, e))
            tool_results.append({"name": call.name, "data": e})
            steps.append(tool_step(call.name, e, time.time() - start))
    
    # Build the tool response message
    tool_response = tool_reply(calls_and_results)
    conversation = state["conversation"] + [tool_response]
    
    return {
        "conversation": conversation,
        "steps": steps,
        "tool_results": tool_results,
    }


def should_continue(state: State) -> str:
    """Route to tool step if tools requested and under limit, otherwise end."""
    # Check AI call limit first
    if state["ai_calls"] >= MAX_AI_CALLS:
        return END
    
    # Get the last message
    last_message = state["conversation"][-1]
    
    # Check if it has tool calls
    has_tool_calls = any(part.function_call for part in last_message.parts)
    
    if has_tool_calls:
        return "tool"
    else:
        return END


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    # Get available tools
    tools = await list_tools(session)
    
    # Create initial state
    initial_state: State = {
        "conversation": [types.Content(role="user", parts=[types.Part(text=text)])],
        "steps": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "reply": "",
        "tool_results": [],
        "session": session,
        "asker_id": asker_id,
        "tools": tools,
    }
    
    # Build the graph
    graph = StateGraph(State)
    graph.add_node("model", model_node)
    graph.add_node("tool", tool_node)
    
    # Add edges
    graph.set_entry_point("model")
    graph.add_conditional_edges("model", should_continue, {"tool": "tool", END: END})
    graph.add_edge("tool", "model")
    
    # Compile and run
    app = graph.compile()
    final_state = await app.ainvoke(initial_state)
    
    # Return the result
    return {
        "reply": final_state["reply"],
        "steps": final_state["steps"],
        "ai_calls": final_state["ai_calls"],
        "input_tokens": final_state["input_tokens"],
        "output_tokens": final_state["output_tokens"],
        "total_tokens": final_state["total_tokens"],
        "tool_results": final_state["tool_results"],
    }
