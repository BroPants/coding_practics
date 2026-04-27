import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import merge

CASES = [
    ([[1,3],[2,6],[8,10],[15,18]],  [[1,6],[8,10],[15,18]]),
    ([[1,4],[4,5]],                  [[1,5]]),
    ([[1,4],[2,3]],                  [[1,4]]),
    ([[1,4],[0,4]],                  [[0,4]]),
    ([[1,4],[0,0],[5,6]],            [[0,0],[1,4],[5,6]]),
    ([[1,4]],                        [[1,4]]),
]


def run_tests():
    passed = 0
    for i, (intervals, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = merge([x[:] for x in intervals])
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [16] Case {i}: FAIL | input={intervals} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
