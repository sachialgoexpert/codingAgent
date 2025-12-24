User Prompt
   ↓
Planner Agent (Architecture & Design)
   ↓
Task Decomposer
   ↓
Code Generator Agent
   ↓
Reviewer / Refactor Agent
   ↓
Executor (run / test)
   ↓
Memory (vector + state)


Core Components You Need
. LLM (Reasoning Brain)

2. Planner / Architect Agent (MOST IMPORTANT)
Responsibilities

Decide architecture

Decide folder structure

Choose design patterns

Define interfaces
3. Task Decomposer Agent
1. Create project skeleton
2. Define Pydantic models
3. Create DB session
4. Implement services
5. Add API routes
6. Write unit tests
4. Code Generator Agent

Now it writes one task at a time.

Rules:

One file per prompt

No assumptions

Follow architecture strictly

5. Reviewer / Refactor Agent (Quality Gate)

This agent:

Detects bad practices

Refactors code

Enforces PEP8

Suggests improvements

Review this file for:
- SOLID violations
- Naming issues
- Performance risks

6. Execution & Feedback Loop

You must allow the agent to run code.

Options:

subprocess for Python execution

Docker sandbox

Pytest runner

Memory System (RAG for Code)

Use ChromaDB / FAISS (you already know this well).

Store:

Past architectures

Design decisions

Code snippets

Common bugs & fixes

Retrieve:

“How did we design FastAPI last time?”

“Standard logging module”

Tasks
1. Create project skeleton
2. Define Pydantic models
3. Create DB session
4. Implement services
5. Add API routes
6. Write unit tests
