import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import find_kth_largest

CASES = [
    (([3,2,1,5,6,4], 2),        5),
    (([3,2,3,1,2,4,5,5,6], 4),  4),
    (([1], 1),                   1),
    (([2,1], 1),                 2),
    (([2,1], 2),                 1),
    (([7,6,5,4,3,2,1], 5),       3),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = find_kth_largest(args[0][:], args[1])
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [18] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
