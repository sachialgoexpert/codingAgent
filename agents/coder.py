# agents/coder.py

from memory.state import CodeAgentState
from utils.llm import coder_llm
from utils.files import write_file
import json
from langchain_core.messages import AIMessage
from typing import Union, List, Dict, Any


def _normalize_content(
    content: Union[str, List[Union[str, Dict[str, Any]]]]
) -> str:
    """
    Normalize LLM response content to a string.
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
                # tool / structured response fallback
                parts.append(json.dumps(item))
        return "\n".join(parts)

    raise TypeError(f"Unsupported LLM content type: {type(content)}")


def _extract_code(response: AIMessage) -> str:
    """
    Extract pure Python code from LLM response.
    Safe for Pylance and LangChain.
    """
    raw_content = _normalize_content(response.content)
    content = raw_content.strip()

    if content.startswith("```"):
        content = content.split("```", maxsplit=2)[1]
        content = content.replace("python", "", 1).strip()

    return content


def coder_node(state: CodeAgentState) -> CodeAgentState:
    task = state["current_task"]

    prompt = f"""
You are a Senior Python Engineer.

Rules:
- Follow architecture strictly
- Write PRODUCTION-READY Python
- One file only
- No explanations
- Do NOT wrap code in markdown unless unavoidable

Architecture:
{json.dumps(state["architecture"], indent=2)}

Task:
{json.dumps(task, indent=2)}
"""

    response = coder_llm.invoke(prompt)

    if not isinstance(response, AIMessage):
        raise TypeError("LLM did not return an AIMessage")

    code = _extract_code(response)

    file_path = task["path"]
    write_file(file_path, code)

    state["generated_files"][file_path] = code
    return state
