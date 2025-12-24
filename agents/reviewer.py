# agents/reviewer.py

from memory.state import CodeAgentState
from utils.llm import reviewer_llm
import json
from langchain_core.messages import AIMessage
from typing import Union, List, Dict, Any


def _normalize_content(
    content: Union[str, List[Union[str, Dict[str, Any]]]]
) -> str:
    """
    Normalize LLM response content into a string.
    Handles str | list[str | dict].
    """
    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                parts.append(json.dumps(item))
        return "\n".join(parts)

    raise TypeError(f"Unsupported LLM content type: {type(content)}")


def reviewer_node(state: CodeAgentState) -> CodeAgentState:
    prompt = f"""
You are a Staff Python Engineer.

Review the following codebase for:
- SOLID violations
- Security issues
- Performance problems
- Maintainability

Rules:
- Be strict
- Be precise
- No markdown
- No explanations unless FAIL

Architecture:
{json.dumps(state["architecture"], indent=2)}

Code:
{json.dumps(state["generated_files"], indent=2)}

Respond with EXACTLY one of:
PASS
OR
FAIL: <clear fix instructions>
"""

    response = reviewer_llm.invoke(prompt)

    if not isinstance(response, AIMessage):
        raise TypeError("LLM did not return an AIMessage")

    feedback = _normalize_content(response.content).strip()

    if not feedback:
        raise ValueError("Reviewer returned empty feedback")

    state["review_feedback"] = feedback
    return state
