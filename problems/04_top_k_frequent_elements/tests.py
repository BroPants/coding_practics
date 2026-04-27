import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import top_k_frequent

CASES = [
    (([1, 1, 1, 2, 2, 3], 2),       [1, 2]),
    (([1], 1),                        [1]),
    (([1, 2], 2),                     [1, 2]),
    (([4, 1, -1, 2, -1, 2, 3], 2),   [-1, 2]),
    (([1, 1, 1, 2, 2, 3, 3, 3], 3),  [1, 2, 3]),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = top_k_frequent(*args)
            ok = sorted(result) == sorted(expected)
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [04] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
