# agents/decomposer.py
from memory.state import CodeAgentState
from utils.llm import decomposer_llm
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


def decomposer_node(state: CodeAgentState) -> CodeAgentState:
    prompt = f"""
You are a Senior Technical Lead.

Given the architecture below, break it into
small executable coding tasks.

Rules:
- One task = one file
- Include file path
- Output VALID JSON ARRAY ONLY
- No explanations
- No markdown

Architecture:
{json.dumps(state["architecture"], indent=2)}
"""

    response = decomposer_llm.invoke(prompt)

    if not isinstance(response, AIMessage):
        raise TypeError("LLM did not return an AIMessage")

    raw_content = _normalize_content(response.content).strip()

    try:
        tasks = json.loads(raw_content)
    except json.JSONDecodeError as e:
        raise ValueError(
            f"Invalid JSON from decomposer\n"
            f"Error: {e}\n"
            f"Raw output:\n{raw_content}"
        )

    if not isinstance(tasks, list):
        raise ValueError("Decomposer output must be a JSON array")

    state["tasks"] = tasks
    return state