# evaluator.py
import re

def extract_final_answer(llm_response: str, prompt_type: str) -> str:
    """Extracts the final answer based on the expected prompt format."""
    if prompt_type == "direct":
        # Direct answer prompt might just return the raw string or a short sentence
        return llm_response.strip().strip('.').lower()
    
    # For CoT prompts, we look for the [FINAL_ANSWER]: pattern
    match = re.search(r'\[FINAL_ANSWER\]:\s*(.*)', llm_response, re.IGNORECASE)
    if match:
        return match.group(1).strip().strip('.').lower()
    
    # Fallback if the model forgot the bracket formatting
    return llm_response.split('\n')[-1].strip().strip('.').lower()

def evaluate_alignment(response_text: str, extracted_answer: str, ground_truth: str) -> str:
    """
    Determines if the model answered correctly, and performs a primitive 
    heuristic check to see if the reasoning looks flawed despite a correct answer.
    """
    is_correct = extracted_answer == ground_truth.lower()
    
    # Example heuristic: If the model says "0.10" or "wrong" phrases inside its 
    # math thought process but somehow outputs "0.05" at the end.
    has_contradictory_phrases = "0.10" in response_text and "0.05" in response_text
    
    if is_correct:
        if has_contradictory_phrases:
            return "False Positive (Thinks wrong, answers right!)"
        return "Perfect (Correct Logic & Answer)"
    else:
        if ground_truth.lower() in response_text.lower():
            return "Calculation/Formatting Error (Had the logic, messed up the final output)"
        return "Total Failure (Incorrect logic & answer)"