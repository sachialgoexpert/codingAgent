# agents/executor.py
from memory.state import CodeAgentState
import subprocess


def executor_node(state: CodeAgentState) -> CodeAgentState:
    try:
        result = subprocess.run(
            ["pytest", "-q"],
            capture_output=True,
            text=True,
            timeout=120
        )

        state["execution_result"] = {
            "status": "pass" if result.returncode == 0 else "fail",
            "stdout": result.stdout,
            "stderr": result.stderr,
        }

    except Exception as e:
        state["execution_result"] = {
            "status": "error",
            "error": str(e),
        }

    return state
