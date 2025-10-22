#!/usr/bin/env python3
"""
Dead Prompt Battery Test Runner for Llama 4 (via Groq)
Runs all 12 tests from prompts.json and saves raw outputs to text files.
"""

import json
import os
from pathlib import Path
from groq import Groq
from dotenv import load_dotenv

# Load environment variables from .env file in root directory
# Path: results/llama-4 -> results -> dead-prompt-battery-v1 -> experiments -> research -> DeadPromptRsrch
env_path = Path(__file__).parent.parent.parent.parent.parent.parent / '.env'
load_dotenv(dotenv_path=env_path)

# Get API key from environment
api_key = os.getenv('GROQ_API_KEY')
if not api_key:
    raise ValueError(f"GROQ_API_KEY not found in environment variables. Checked: {env_path}")

# Initialize Groq client
# Note: If you get proxy errors, upgrade httpx: pip install --upgrade httpx
client = Groq(api_key=api_key)

# Constants
MODEL_NAME = "meta-llama/llama-4-scout-17b-16e-instruct"
PROMPTS_FILE = "../../prompts.json"
OUTPUT_DIR = Path(__file__).parent

def load_prompts():
    """Load test prompts from JSON file."""
    prompts_path = OUTPUT_DIR / PROMPTS_FILE
    with open(prompts_path, 'r') as f:
        data = json.load(f)
    return data['tests']

def run_single_test(test_id, test_code, prompt):
    """Run a single test and return the response."""
    print(f"\n{'='*60}")
    print(f"Running Test {test_id} ({test_code})...")
    print(f"{'='*60}")

    try:
        completion = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=1,
            max_completion_tokens=1024,
            top_p=1,
            stream=True,
            stop=None
        )

        # Collect streamed response
        response_text = ""
        for chunk in completion:
            content = chunk.choices[0].delta.content or ""
            response_text += content

        print(f"✓ Test {test_id} completed ({len(response_text)} chars)")
        return response_text

    except Exception as e:
        error_msg = f"ERROR: Test {test_id} failed: {str(e)}"
        print(f"✗ {error_msg}")
        return error_msg

def save_response(test_code, response_text):
    """Save response to a text file."""
    filename = OUTPUT_DIR / f"3test_{test_code}_raw.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(response_text)
    print(f"  → Saved to {filename.name}")

def main():
    """Main execution function."""
    print("="*60)
    print("Dead Prompt Battery - Llama 4 Test Runner (via Groq)")
    print(f"Model: {MODEL_NAME}")
    print("="*60)

    # Load all test prompts
    tests = load_prompts()
    total_tests = len(tests)

    print(f"\nLoaded {total_tests} tests from prompts.json")
    print("Starting test execution...\n")

    # Run each test
    completed = 0
    failed = 0

    for test in tests:
        test_id = test['id']
        test_code = test['test_code']
        prompt = test['prompt']

        # Run test
        response = run_single_test(test_id, test_code, prompt)

        # Save response
        save_response(test_code, response)

        if "ERROR:" in response:
            failed += 1
        else:
            completed += 1

    # Summary
    print("\n" + "="*60)
    print("TEST EXECUTION COMPLETE")
    print("="*60)
    print(f"Total Tests:     {total_tests}")
    print(f"Completed:       {completed}")
    print(f"Failed:          {failed}")
    print("\nRaw outputs saved in current directory.")
    print("Next step: Run analysis using evaluation_criteria.md")
    print("="*60)

if __name__ == "__main__":
    main()
