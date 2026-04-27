import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import can_finish

CASES = [
    ((2, [[1, 0]]),                    True),
    ((2, [[1, 0], [0, 1]]),            False),
    ((1, []),                          True),
    ((5, [[1,4],[2,4],[3,1],[3,2]]),    True),
    ((3, [[0,1],[0,2],[1,2]]),          True),
    ((3, [[0,1],[1,2],[2,0]]),          False),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = can_finish(*args)
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [12] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
