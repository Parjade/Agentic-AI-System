from langgraph.graph import StateGraph
from typing import TypedDict, List
from tools import *

class State(TypedDict):
    question: str
    decision: str
    answer: str
    code: str
    execution_output: str
    sources: List[str]


# -------- PLANNER --------
def planner(state):
    return {"decision": llm_planner(state["question"])}


# -------- SEARCH --------
def search_node(state):
    result, sources = search_tool_fn(state["question"])
    return {"answer": result, "sources": sources}


# -------- CODE --------
def code_writer(state):
    return {"code": generate_code(state["question"])}


def code_executor(state):
    return {"execution_output": execute_code(state["code"])}


# -------- RESPONSE GENERATOR (LLM-BASED DECISION) --------
def response_generator(state):
    question = state["question"]

    answer = state.get("answer", "")
    code = state.get("code", "")
    output = state.get("execution_output", "")
    sources = state.get("sources", [])

    # 🔥 Ask LLM what should be included
    try:
        decision = client.chat.completions.create(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": f"""
For this question, decide what the final answer should include:

Options:
- explanation
- code
- both

Question: {question}

Return only one word: explanation, code, or both
"""
            }]
        )

        choice = decision.choices[0].message.content.strip().lower()

    except:
        choice = "both"  # fallback

    # 🔥 Ensure required parts exist
    if choice in ["explanation", "both"] and not answer:
        explanation, src = search_tool_fn(question)
        answer = explanation
        sources = src

    if choice in ["code", "both"] and not code:
        generated_code = generate_code(question)
        execution = execute_code(generated_code)

        code = generated_code
        output = execution

    return {
        "answer": answer,
        "code": code,
        "execution_output": output,
        "sources": sources
    }


# -------- GRAPH --------
builder = StateGraph(State)

builder.add_node("planner", planner)
builder.add_node("search", search_node)
builder.add_node("code_writer", code_writer)
builder.add_node("code_executor", code_executor)
builder.add_node("response", response_generator)

builder.set_entry_point("planner")

builder.add_conditional_edges(
    "planner",
    lambda x: x["decision"],
    {
        "search": "search",
        "code": "code_writer",
        "reject": "response"
    }
)

builder.add_edge("search", "response")
builder.add_edge("code_writer", "code_executor")
builder.add_edge("code_executor", "response")

builder.set_finish_point("response")

graph = builder.compile()


def run_agent(question):
    return graph.invoke({"question": question})