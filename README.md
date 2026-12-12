# Python Programming Questions & Solutions

A structured collection of **154+ Python programming practice questions** designed to improve logical thinking, problem-solving skills, and core programming concepts.

The question set covers number-based problems, mathematical logic, arrays/lists, strings, searching, sorting, number series, and common coding interview patterns. Solutions are organized using a **Python package-based architecture**, keeping related problems in separate modules instead of placing everything in one large file.

## Topics Covered

- **Numbers and mathematics:** Prime numbers, factors, factorials, digit operations, GCD, LCM, and decimal-to-binary conversion.
- **Special numbers:** Armstrong, palindrome, Strong, Perfect, Neon, Spy, Sunny, Automorphic, Harshad, Twisted Prime, Mega Prime, and more.
- **Arrays and lists:** Searching, sorting, duplicates, frequency counting, rotation, merging, rearrangement, and subarray-style problems.
- **Strings:** Reversal, palindrome checks, character frequency, anagrams, substrings, compression, and pattern-based problems.
- **Series and sequences:** Prime series, Fibonacci, Tribonacci, Lucas, factorial series, and Collatz sequence.
- **Algorithms:** Merge Sort, Quick Sort, and other problem-solving techniques.

## Project Architecture

Solutions are grouped into Python packages/modules by topic. A suggested structure is:

```text
Python-Question/
│
├── README.md
├── Question_File.py
│
├── number_problems/
│   ├── __init__.py
│   ├── prime_numbers.py
│   ├── digit_operations.py
│   ├── factorials.py
│   └── special_numbers.py
│
├── array_problems/
│   ├── __init__.py
│   ├── array_basics.py
│   ├── searching.py
│   └── sorting.py
│
├── string_problems/
│   ├── __init__.py
│   ├── string_basics.py
│   └── string_algorithms.py
│
└── series_problems/
    ├── __init__.py
    └── number_series.py
```

*Note: This is an illustrative structure. Update the folder and module names if your actual repository uses a different package layout.*

## How to Use

1. Clone the repository:
   ```bash
   git clone https://github.com/Aryan2315/Python-Question.git
   ```
2. Open the project folder:
   ```bash
   cd Python-Question
   ```
3. Run a Python file using:
   ```bash
   python path/to/file.py
   ```

For example:
```bash
python number_problems/prime_numbers.py
```

Run the relevant module or script for the problem you want to practise. Some modules may contain multiple solutions; check the function names and examples inside each file.

## Learning Goals

- Build strong programming fundamentals.
- Practise breaking problems into smaller steps.
- Improve loops, conditions, functions, and data-structure usage.
- Learn to organize reusable code with Python packages and modules.
- Develop confidence in solving beginner-to-intermediate coding problems.

## Contributions and Improvements

This is a learning and practice repository. Solutions can be improved over time for readability, correctness, efficiency, and edge-case handling.

If you find an issue or have a better approach, feel free to suggest an improvement.

---

**Language:** Python  
**Repository:** [Python-Question](https://github.com/Aryan2315/Python-Question)
