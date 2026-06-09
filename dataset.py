# dataset.py

PROBLEMS = [
    {
        "id": 1,
        "type": "math_trap",
        "question": "A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost in dollars? (Respond with just the number, e.g., 0.05)",
        "expected_answer": "0.05"
    },
    {
        "id": 2,
        "type": "logic_ordering",
        "question": "Alice is older than Bob. Charlie is older than Alice. Is Bob older than Charlie? (Respond with Yes or No)",
        "expected_answer": "No"
    },
    {
        "id": 3,
        "type": "state_tracking",
        "question": "A cup is placed upside down on a table. You turn it over 31 times. Is the cup right-side up or upside down at the end?",
        "expected_answer": "right-side up"
    }
]