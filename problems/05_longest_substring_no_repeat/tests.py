import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import length_of_longest_substring

CASES = [
    (("abcabcbb",), 3),
    (("bbbbb",),    1),
    (("pwwkew",),   3),
    (("",),         0),
    (("abcd",),     4),
    (("dvdf",),     3),
    ((" ",),        1),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = length_of_longest_substring(*args)
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [05] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
