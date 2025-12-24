# agents/graph.py
from langgraph.graph import StateGraph, END
from memory.state import CodeAgentState

from agents.planner import planner_node
from agents.decomposer import decomposer_node
from agents.coder import coder_node
from agents.reviewer import reviewer_node
from agents.executor import executor_node


def should_continue_coding(state: CodeAgentState) -> str:
    """
    Decide whether to move to next task or review
    """
    if state["task_index"] < len(state["tasks"]):
        return "coder"
    return "reviewer"


def review_decision(state: CodeAgentState) -> str:
    """
    Decide whether code passes review
    """
    feedback = state.get("review_feedback", "")
    if feedback.startswith("PASS"):
        return "executor"
    return "coder"


def load_next_task(state: CodeAgentState) -> CodeAgentState:
    idx = state["task_index"]
    state["current_task"] = state["tasks"][idx]
    state["task_index"] += 1
    return state


def build_code_agent():
    graph = StateGraph(CodeAgentState)

    # Nodes
    graph.add_node("planner", planner_node)
    graph.add_node("decomposer", decomposer_node)
    graph.add_node("load_task", load_next_task)
    graph.add_node("coder", coder_node)
    graph.add_node("reviewer", reviewer_node)
    graph.add_node("executor", executor_node)

    # Edges
    graph.set_entry_point("planner")

    graph.add_edge("planner", "decomposer")
    graph.add_edge("decomposer", "load_task")

    graph.add_conditional_edges(
        "load_task",
        should_continue_coding,
        {
            "coder": "coder",
            "reviewer": "reviewer",
        },
    )

    graph.add_edge("coder", "load_task")

    graph.add_conditional_edges(
        "reviewer",
        review_decision,
        {
            "executor": "executor",
            "coder": "coder",
        },
    )

    graph.add_edge("executor", END)

    return graph.compile()
