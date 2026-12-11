# Expression Tree Evaluator

**DSA II – Case Study No. 22 | Binary Trees**  
**Language:** Python 3  
**Student:** Satvik Pujari  
**Roll Number:** 150096725106

## Overview

This project evaluates mathematical expressions written in **space-separated postfix notation**. It supports addition, subtraction, multiplication, division, negative numbers, and decimal operands.

Two approaches are implemented and compared:

1. **Expression Tree:** Builds a binary expression tree using a stack, then evaluates it recursively.
2. **Direct Postfix Stack:** Evaluates the expression directly with a stack, without building a tree.

Both approaches should return the same result for a valid expression.

## Example

**Input**
```text
5 3 + 2 *
```

This represents `(5 + 3) * 2`.

**Output**
```text
16
```

## How It Works

### 1. Build the expression tree
- Read tokens from left to right.
- Push each number as a leaf node.
- When an operator appears, pop the right operand first and then the left operand.
- Create an operator node with those two children and push it back.
- The remaining node is the root of the expression tree.

### 2. Evaluate the tree
- A number node returns its value.
- An operator node recursively evaluates its left and right children, then applies the operator.

### 3. Evaluate directly with a stack
- Push number tokens.
- For an operator, pop the right operand and then the left operand.
- Calculate the result and push it back.
- The final stack value is the answer.

## Supported Operators

| Operator | Operation |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |

## Run the Program

Requires Python 3. No third-party packages are required for the core evaluator.

```bash
git clone https://github.com/satvik-ap/Expression-Tree-Evaluator.git
cd Expression-Tree-Evaluator
python3 expression_tree_evaluator.py
```

Enter a postfix expression when prompted, using spaces between tokens.

## Input Validation

The program checks for common invalid inputs, including:
- Empty expressions
- Invalid tokens
- Missing operands
- Extra operands
- Division by zero

## Testing

The repository includes **17 test cases** covering basic arithmetic, nested expressions, negative and decimal values, zero, invalid tokens, malformed expressions, and division by zero.

**Recorded result: 17/17 tests passed.**

Test data: [test_cases.csv](test_cases.csv)

## Complexity Analysis

Let `n` be the number of tokens and `h` the height of the expression tree.

| Operation | Time | Auxiliary space |
|---|---:|---:|
| Build expression tree | O(n) | O(n) |
| Recursive tree evaluation | O(n) | O(h) call stack |
| Direct postfix stack evaluation | O(n) | O(n) |

## Benchmark and Results

The benchmark data and comparison graphs are included in the repository:
- [Benchmark results (CSV)](benchmark_results.csv)
- [Runtime comparison](reports/runtime_comparison.png)
- [Memory comparison](reports/memory_comparison.png)

In the recorded benchmark, direct postfix stack evaluation used less runtime and peak memory in the tested environment. Actual measurements can vary by machine and input.

## Project Files

| File / Folder | Purpose |
|---|---|
| `expression_tree_evaluator.py` | Main Python implementation |
| `test_cases.csv` | Test cases |
| `benchmark_results.csv` | Benchmark measurements |
| `reports/` | Final report, presentation, and performance graphs |
| `reports/README.txt` | Additional report notes |

## Reports and Presentation

- [Final Analytical Report (PDF)](reports/Expression_Tree_Evaluator_Final_Report.pdf)
- [Project Presentation (PPTX)](reports/Expression_Tree_Evaluator_Presentation_Simple.pptx)

## Conclusion

This case study demonstrates how stacks, binary trees, and recursion can be used to evaluate postfix expressions. It also compares tree-based evaluation with direct stack evaluation in terms of time and memory usage.
