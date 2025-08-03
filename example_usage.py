from test_evaluator import evaluate_test_cases

def divide(a, b):
    return a / b

test_cases = [
    {"input": (10, 2), "expected_output": 5},
    {"input": (9, 3), "expected_output": 3},
    {"input": (5, 0), "expected_output": "Error"},  # Will raise error
]

evaluate_test_cases(divide, test_cases)
