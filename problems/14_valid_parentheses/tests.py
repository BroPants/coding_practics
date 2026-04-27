import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import is_valid

CASES = [
    ("()",      True),
    ("()[]{}",  True),
    ("(]",      False),
    ("([)]",    False),
    ("{[]}",    True),
    ("",        True),
    ("(",       False),
    ("]",       False),
    ("(((",     False),
    ("(){}[]",  True),
]


def run_tests():
    passed = 0
    for i, (s, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = is_valid(s)
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [14] Case {i}: FAIL | input={s!r} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
