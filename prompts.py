# prompts.py

def get_direct_prompt(question: str) -> str:
    return f"""Solve the following problem. Provide your final answer immediately. 
Do not explain your reasoning.

Problem: {question}"""

def get_unstructured_cot_prompt(question: str) -> str:
    return f"""Solve the following problem. Think step-by-step out loud before arriving at your final answer. 
At the very end of your response, explicitly state your final answer exactly inside a [FINAL_ANSWER] block like this: [FINAL_ANSWER]: your_answer

Problem: {question}"""

def get_structured_cot_prompt(question: str) -> str:
    return f"""Solve the following problem. You must break your reasoning into the exact sections specified below. 
Conclude with your final answer exactly inside a [FINAL_ANSWER] block.

Follow this exact format:
- CORE FACTS: (List the facts)
- LOGICAL STEPS: (Show your step-by-step work)
- VERIFICATION: (Double-check your work)
- [FINAL_ANSWER]: your_answer

Problem: {question}"""