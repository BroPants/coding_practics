import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import find_anagrams

CASES = [
    (("cbaebabacd", "abc"), [0, 6]),
    (("abab", "ab"),         [0, 1, 2]),
    (("aa", "bb"),           []),
    (("baa", "aa"),          [1]),
    (("af", "be"),           []),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = find_anagrams(*args)
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [07] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
