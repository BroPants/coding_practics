# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a personal coding interview practice repository. The primary file is `coding_questions.md`, which contains a curated set of 20 core problems (Easy–Medium level) organized by topic.

## Problem Topics Covered

- **Hash Table / Array**: Two Sum, Group Anagrams, Longest Consecutive Sequence, Top K Frequent Elements
- **Sliding Window**: Longest Substring Without Repeating Characters, Minimum Window Substring, Find All Anagrams
- **Two Pointers**: 3Sum, Container With Most Water, Move Zeroes
- **Graph / BFS / DFS**: Number of Islands, Course Schedule, Rotting Oranges
- **Stack**: Valid Parentheses, Daily Temperatures
- **Sorting / Binary Search**: Merge Intervals, Search in Rotated Sorted Array
- **Heap**: Kth Largest Element
- **Design**: LRU Cache, Design Queue

## Directory Structure

```
problems/
  01_two_sum/
    solution.py    # Python solution (fill in the TODO)
    solution.cpp   # C++ solution (fill in the TODO)
    tests.py       # test cases with run_tests() -> (passed, total)
  02_group_anagrams/
  ...  (same pattern for all 20 problems)
run_tests.py       # aggregate test runner
```

## Running Tests

Python is managed via Anaconda at `F:\anaconda\python.exe`.

```bash
# Run all 20 problems
F:\anaconda\python.exe run_tests.py

# Run a single problem (by prefix)
F:\anaconda\python.exe run_tests.py 01

# Run one problem's tests directly
F:\anaconda\python.exe problems\01_two_sum\tests.py
```

C++ — compile and run manually per problem:
```bash
g++ -std=c++17 -o sol problems/01_two_sum/solution.cpp && ./sol
```

## Working Convention

Solutions are implemented in **Python or C++**. When writing solutions:
- Explain the approach before coding
- Prioritize readability and correctness over brevity
