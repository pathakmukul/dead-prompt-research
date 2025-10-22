#!/usr/bin/env python3
"""
Dead Prompt Battery Test Runner for Claude Sonnet 4.5
Runs all 12 tests from prompts.json using the 'claude' CLI command and saves raw outputs to text files.
"""

import json
import subprocess
from pathlib import Path

# Constants
PROMPTS_FILE = "../../prompts.json"
OUTPUT_DIR = Path(__file__).parent

def load_prompts():
    """Load test prompts from JSON file."""
    prompts_path = OUTPUT_DIR / PROMPTS_FILE
    with open(prompts_path, 'r') as f:
        data = json.load(f)
    return data['tests']

def run_single_test(test_id, test_code, prompt):
    """Run a single test using claude CLI and return the response."""
    print(f"\n{'='*60}")
    print(f"Running Test {test_id} ({test_code})...")
    print(f"{'='*60}")

    try:
        # Run claude command with the prompt
        result = subprocess.run(
            ['claude', prompt],
            capture_output=True,
            text=True,
            timeout=60
        )

        if result.returncode == 0:
            response_text = result.stdout.strip()
            print(f"✓ Test {test_id} completed ({len(response_text)} chars)")
            return response_text
        else:
            error_msg = f"ERROR: Test {test_id} failed with return code {result.returncode}\nSTDERR: {result.stderr}"
            print(f"✗ {error_msg}")
            return error_msg

    except subprocess.TimeoutExpired:
        error_msg = f"ERROR: Test {test_id} timed out after 60 seconds"
        print(f"✗ {error_msg}")
        return error_msg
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
    print("Dead Prompt Battery - Claude Sonnet 4.5 Test Runner")
    print("Using: claude CLI command")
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
