from typing import TypedDict, List, Dict

class CodeAgentState(TypedDict):
    user_spec: str
    architecture: Dict
    tasks: List[Dict]
    current_task: Dict
    generated_files: Dict[str, str]
    execution_result: Dict
    review_feedback: str
    task_index:int
