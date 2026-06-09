# main.py
import os
import time
import httpx
import urllib3
from openai import OpenAI  # Swapped from anthropic to openai
from dotenv import load_dotenv

from dataset import PROBLEMS
import prompts
import evaluator

# 1. Disable SSL console warnings for corporate proxy bypass
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 2. Load environment variables from the .env file
load_dotenv()

# 3. Grab your OpenAI key
raw_key = os.getenv("OPENAI_API_KEY")
api_key = raw_key.strip() if raw_key else None

if api_key:
    print(f"🔑 OpenAI Key Detected! Starts with: '{api_key[:12]}', Length: {len(api_key)} chars")
else:
    print("❌ No OpenAI key detected in your .env file!")

# 4. Create a custom HTTP client to bypass corporate SSL interception
custom_http_client = httpx.Client(verify=False)

# 5. Initialize the OpenAI Client
client = OpenAI(
    api_key=api_key,
    http_client=custom_http_client
)

# Using GPT-4o for our logic reasoning benchmark
MODEL_NAME = "gpt-4o"

def get_llm_response(prompt: str) -> str:
    """Helper function to send a prompt to OpenAI."""
    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            temperature=0.0,  # Keeps the benchmark reliable and deterministic
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"API Error: {str(e)}"

def run_benchmark():
    print("\n🚀 Starting OpenAI CoT Benchmarking Lab...\n")
    
    prompt_strategies = ["direct", "unstructured_cot", "structured_cot"]
    
    for item in PROBLEMS:
        print("="*60)
        print(f"PROBLEM ID {item['id']} ({item['type']})")
        print(f"Question: {item['question']}")
        print(f"Expected Answer: {item['expected_answer']}")
        print("="*60)
        
        for strategy in prompt_strategies:
            print(f"\n👉 Running strategy: [{strategy.upper()}]")
            
            # Fetch the correct prompt template from prompts.py
            if strategy == "direct":
                prompt = prompts.get_direct_prompt(item['question'])
            elif strategy == "unstructured_cot":
                prompt = prompts.get_unstructured_cot_prompt(item['question'])
            else:
                prompt = prompts.get_structured_cot_prompt(item['question'])
                
            # Get LLM response
            response = get_llm_response(prompt)
            
            # Extract and evaluate the answer using our evaluator logic
            extracted = evaluator.extract_final_answer(response, strategy)
            status = evaluator.evaluate_alignment(response, extracted, item['expected_answer'])
            
            # Print results
            print(f"--- Raw Response Preview ---")
            print(response[:300] + ("..." if len(response) > 300 else ""))
            print(f"----------------------------")
            print(f"Extracted Answer: {extracted}")
            print(f"Evaluation Status: {status}")
            
            # Brief pause for safety
            time.sleep(1)
        print("\n")

if __name__ == "__main__":
    run_benchmark()