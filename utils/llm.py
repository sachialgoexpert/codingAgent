from langchain_groq import ChatGroq

# Planner – architecture & reasoning
planner_llm = ChatGroq(
    model="deepseek-r1-distill-llama-70b",
    temperature=0
)

# Decomposer – task breakdown
decomposer_llm = ChatGroq(
    model="llama-3.1-70b",
    temperature=0
)

# Coder – deterministic code generation
coder_llm = ChatGroq(
    model="qwen2.5-coder-32b",
    temperature=0
)

# Reviewer – quality gate
reviewer_llm = ChatGroq(
    model="llama-3.1-70b",
    temperature=0
)
