# agents/planner.py

from memory.state import CodeAgentState
from utils.llm import planner_llm
import yaml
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


def planner_node(state: CodeAgentState) -> CodeAgentState:
    prompt = f"""
You are a Principal Python Software Architect.

Rules:
- DO NOT write code
- Design scalable, testable architecture
- Use industry best practices
- Output VALID YAML ONLY
- No explanations
- No markdown

User Requirement:
{state["user_spec"]}
"""

    response = planner_llm.invoke(prompt)

    if not isinstance(response, AIMessage):
        raise TypeError("LLM did not return an AIMessage")

    raw_content = _normalize_content(response.content).strip()

    try:
        architecture = yaml.safe_load(raw_content)
    except yaml.YAMLError as e:
        raise ValueError(
            f"Invalid YAML from planner\n"
            f"Error: {e}\n"
            f"Raw output:\n{raw_content}"
        )

    if not isinstance(architecture, dict):
        raise ValueError("Planner output must be a YAML mapping (dict)")

    state["architecture"] = architecture
    state["generated_files"] = {}

    return state
