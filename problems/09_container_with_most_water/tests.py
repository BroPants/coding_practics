import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import max_area

CASES = [
    (([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49),
    (([1, 1],),                        1),
    (([4, 3, 2, 1, 4],),               16),
    (([1, 2, 1],),                     2),
    (([2, 3, 4, 5, 18, 17, 6],),       17),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = max_area(*args)
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [09] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
