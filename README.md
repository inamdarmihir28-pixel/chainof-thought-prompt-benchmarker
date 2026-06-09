# 🚀 Chain-of-Thought (CoT) Prompting Benchmarker
**A lightweight, modular Python framework designed to analyze and benchmark how Large Language Models (LLMs) handle complex logic puzzles and math problems. This lab compares direct responses against various reasoning-based prompting paradigms to measure absolute correctness and track alignment between thinking paths and final outputs.
By isolating the orchestration pipeline, prompt templates, and evaluation mechanics, this project allows researchers and developers to easily observe instances where a model "thinks incorrectly but guesses right" (false positives) or struggles under rigid structural formatting constraints.**
---

**Project Architecture**
main.py: The orchestrator that loads variables, configures the httpx corporate network bypass client, calls OpenAI, and prints metrics.
prompts.py: The central library housing your structural string templates.
dataset.py: The evaluation suite containing logic traps, ordering problems, and state-tracking riddles.
evaluator.py: The evaluation script utilizing regex to isolate thinking processes from final outcomes.

## 🛠️ Setup & Installation
Follow these steps to configure and run the benchmark locally on your machine.

### 1. Clone the Repository
```bash
git clone [https://github.com/your-username/cot-prompt-benchmarker.git](https://github.com/your-username/cot-prompt-benchmarker.git)
cd cot-prompt-benchmarker
**2. Install Dependencies**
Install the required packages using the official package repository hosts:
pip install -r requirements.txt
**3. Environment Configuration**
Create a secure environment file by copying the template file: cp .env.example .env
Open the newly created .env file and insert your OpenAI API key: OPENAI_API_KEY=sk-proj-your_actual_key_here2
**4. Execute the Benchmark**
Run the core orchestration engine to start evaluating the dataset: python main.py

How to Experiment & Add Custom CoT Strategies
This framework is completely decoupled. The extraction utility in evaluator.py relies on parsing text that terminates with a [FINAL_ANSWER]: block. As long as your custom prompts instruct the model to include this block at the very end, you can entirely revolutionize how the model is instructed to think.

If you want to modify existing prompts, simply tweak the string templates inside prompts.py. If you want to introduce an entirely new strategy—such as Least-to-Most Prompting—follow this simple two-step example:

Step 1: Define the Template in prompts.py
Append your new reasoning prompt function to the bottom of prompts.py. Ensure you explicitly command the model to output its ultimate conclusion inside the [FINAL_ANSWER]: wrapper:

Python
def get_least_to_most_prompt(question: str) -> str:
    return f"""Solve the following problem by first breaking it down into smaller, sequential sub-problems. 
Solve each sub-problem one by one, and use those building blocks to derive your final conclusion.

Conclude your entire response by stating your final answer exactly inside a [FINAL_ANSWER] block like this:
[FINAL_ANSWER]: your_answer

Problem: {question}"""
**Step 2: Register the Strategy in main.py**
Open main.py, locate the run_benchmark() execution loop, and perform two minor updates to include your new strategy:

Python
def run_benchmark():
    print("\n🚀 Starting OpenAI CoT Benchmarking Lab...\n")
    
    # 1. Add your new strategy keyword to the execution list
    prompt_strategies = ["direct", "unstructured_cot", "structured_cot", "least_to_most"]
    
    for item in PROBLEMS:
        # ... tracking logic ...
        for strategy in prompt_strategies:
            print(f"\n👉 Running strategy: [{strategy.upper()}]")
            
            # 2. Map your keyword to the new prompt function
            if strategy == "direct":
                prompt = prompts.get_direct_prompt(item['question'])
            elif strategy == "unstructured_cot":
                prompt = prompts.get_unstructured_cot_prompt(item['question'])
            elif strategy == "structured_cot":
                prompt = prompts.get_structured_cot_prompt(item['question'])
            elif strategy == "least_to_most":
                prompt = prompts.get_least_to_most_prompt(item['question']) # Your new function
Once registered, execute python main.py again. The evaluation engine will automatically route questions through your new prompt, run them against gpt-4o, parse out the final answer, and classify its new reasoning status!
