import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import two_sum

CASES = [
    (([2, 7, 11, 15], 9),   [0, 1]),
    (([3, 2, 4], 6),         [1, 2]),
    (([3, 3], 6),            [0, 1]),
    (([1, 2, 3, 4, 5], 9),  [3, 4]),
    (([0, 4, 3, 0], 0),      [0, 3]),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = two_sum(*args)
            ok = sorted(result) == sorted(expected)
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [01] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
