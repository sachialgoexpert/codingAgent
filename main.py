# main.py

from agents.graph import build_code_agent
from memory.state import CodeAgentState
import json

def run_code_agent(user_spec: str):
    """
    Initializes the CodeAgent state and runs the full LangGraph pipeline.
    """

    # Initialize the agent state
    initial_state: CodeAgentState = {
        "user_spec": user_spec,
        "architecture": {},
        "tasks": [],
        "current_task": {},
        "generated_files": {},
        "execution_result": {},
        "review_feedback": "",
        "task_index": 0,
    }

    # Build the LangGraph CodeAgent
    agent = build_code_agent()

    # Invoke the agent on the initial state
    final_state = agent.invoke(initial_state)

    # Print summary
    print("\n=== FINAL ARCHITECTURE ===")
    print(json.dumps(final_state["architecture"], indent=2))

    print("\n=== GENERATED FILES ===")
    for path, code in final_state["generated_files"].items():
        print(f"\n--- {path} ---\n{code}")

    print("\n=== REVIEW FEEDBACK ===")
    print(final_state.get("review_feedback", "No feedback"))

    print("\n=== EXECUTION RESULT ===")
    print(final_state.get("execution_result", {}))

    return final_state


if __name__ == "__main__":
    # Example user requirement
    user_spec = """
Build a FastAPI service with PostgreSQL and JWT authentication.
Include a modular folder structure, Pydantic models, and unit tests.
"""
    run_code_agent(user_spec)
