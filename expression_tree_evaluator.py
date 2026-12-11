"""
Expression Tree Evaluator
DSA II - Case Study 22: Binary Trees

Input format: postfix tokens separated by spaces.
Example: 5 3 + 2 *
Supported operators: + - * /
Supported operands: positive and negative numbers (integers or decimals)
"""

import operator
import math
import time
import statistics
import tracemalloc


class Node:
    """One node in the expression tree."""
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def is_number(token):
    """Return True if token is a valid number."""
    try:
        float(token)
        return True
    except ValueError:
        return False


def build_tree(postfix):
    """Build an expression tree from a space-separated postfix expression."""
    tokens = postfix.split()
    if not tokens:
        raise ValueError("Expression is empty.")

    stack = []

    for token in tokens:
        if token in OPERATIONS:
            if len(stack) < 2:
                raise ValueError("Malformed postfix: operator is missing operands.")

            right = stack.pop()
            left = stack.pop()
            stack.append(Node(token, left, right))

        elif is_number(token):
            stack.append(Node(float(token)))

        else:
            raise ValueError("Invalid token: " + token)

    if len(stack) != 1:
        raise ValueError("Malformed postfix: extra operands.")

    return stack[0]


def evaluate_tree(node):
    """Evaluate the expression tree using recursion."""
    if node.left is None and node.right is None:
        return node.value

    left_value = evaluate_tree(node.left)
    right_value = evaluate_tree(node.right)

    if node.value == "/" and right_value == 0:
        raise ZeroDivisionError("Division by zero.")

    return OPERATIONS[node.value](left_value, right_value)


def evaluate_postfix(postfix):
    """Evaluate postfix directly using a stack."""
    tokens = postfix.split()
    if not tokens:
        raise ValueError("Expression is empty.")

    stack = []

    for token in tokens:
        if token in OPERATIONS:
            if len(stack) < 2:
                raise ValueError("Malformed postfix: operator is missing operands.")

            right = stack.pop()
            left = stack.pop()

            if token == "/" and right == 0:
                raise ZeroDivisionError("Division by zero.")

            stack.append(OPERATIONS[token](left, right))

        elif is_number(token):
            stack.append(float(token))

        else:
            raise ValueError("Invalid token: " + token)

    if len(stack) != 1:
        raise ValueError("Malformed postfix: extra operands.")

    return stack[0]


def format_answer(value):
    """Avoid displaying unnecessary .0 for whole-number answers."""
    return f"{value:g}"


def run_tests():
    """Run the case-study test cases and compare both approaches."""
    tests = [
        ("5 3 +", 8, "Basic addition"),
        ("9 4 -", 5, "Subtraction order"),
        ("6 7 *", 42, "Multiplication"),
        ("8 2 /", 4, "Division"),
        ("5 3 + 2 *", 16, "Operator precedence example"),
        ("2 3 4 * +", 14, "Nested operators"),
        ("10 2 3 + *", 50, "Nested expression"),
        ("-5 3 +", -2, "Negative number"),
        ("5 -3 *", -15, "Negative operand"),
        ("7 2 /", 3.5, "Decimal answer"),
        ("0 5 +", 5, "Zero boundary"),
        ("12 3 / 2 -", 2, "Mixed operators"),
        ("5 0 /", None, "Division by zero"),
        ("5 +", None, "Missing operand"),
        ("2 3", None, "Extra operands"),
        ("2 x +", None, "Invalid token"),
        ("", None, "Empty expression"),
    ]

    rows = []
    passed = 0

    for expression, expected, description in tests:
        try:
            tree_answer = evaluate_tree(build_tree(expression))
            stack_answer = evaluate_postfix(expression)
            ok = (expected is not None and
                  math.isclose(tree_answer, expected, rel_tol=1e-9) and
                  math.isclose(stack_answer, expected, rel_tol=1e-9))
            actual = format_answer(tree_answer)
            status = "PASS" if ok else "FAIL"
        except (ValueError, ZeroDivisionError) as error:
            actual = type(error).__name__ + ": " + str(error)
            status = "PASS" if expected is None else "FAIL"
            ok = expected is None

        passed += int(ok)
        rows.append((expression or "(empty)", description, str(expected), actual, status))

    return rows, passed, len(tests)


def benchmark():
    """Measure average runtime and peak traced memory for both methods."""
    sizes = [10, 25, 50, 100, 200]
    results = []

    for operators_count in sizes:
        # Creates a valid left-associated expression with operators_count + 1 operands.
        expression = " ".join(["1"] + ["1 +" for _ in range(operators_count)])

        timings = {"Tree": [], "Postfix stack": []}
        peaks = {}

        for method_name, method in [
            ("Tree", lambda: evaluate_tree(build_tree(expression))),
            ("Postfix stack", lambda: evaluate_postfix(expression)),
        ]:
            for _ in range(80):
                start = time.perf_counter()
                method()
                timings[method_name].append(time.perf_counter() - start)

            tracemalloc.start()
            method()
            _, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            peaks[method_name] = peak

        results.append({
            "tokens": 2 * operators_count + 1,
            "tree_time_ms": statistics.mean(timings["Tree"]) * 1000,
            "stack_time_ms": statistics.mean(timings["Postfix stack"]) * 1000,
            "tree_peak_kb": peaks["Tree"] / 1024,
            "stack_peak_kb": peaks["Postfix stack"] / 1024,
        })

    return results


def main():
    print("EXPRESSION TREE EVALUATOR")
    print("Enter postfix tokens separated by spaces.")
    expression = input("Postfix expression: ")

    try:
        root = build_tree(expression)
        answer = evaluate_tree(root)
        stack_answer = evaluate_postfix(expression)
        print("Expression tree answer:", format_answer(answer))
        print("Postfix stack answer:", format_answer(stack_answer))
    except (ValueError, ZeroDivisionError) as error:
        print("Error:", error)

    print("\\nRunning case-study tests...")
    rows, passed, total = run_tests()
    for expression, description, expected, actual, status in rows:
        print(f"{status}: {expression} | {description} | {actual}")
    print(f"Test result: {passed}/{total} passed")


if __name__ == "__main__":
    main()
