import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import longest_consecutive

CASES = [
    (([100, 4, 200, 1, 3, 2],),      4),
    (([0, 3, 7, 2, 5, 8, 4, 6, 0, 1],), 9),
    (([],),                           0),
    (([1],),                          1),
    (([1, 2, 0, 1],),                 3),
    (([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6],), 7),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = longest_consecutive(*args)
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [03] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
