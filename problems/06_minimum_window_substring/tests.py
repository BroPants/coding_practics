import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import min_window

CASES = [
    (("ADOBECODEBANC", "ABC"), "BANC"),
    (("a", "a"),               "a"),
    (("a", "aa"),              ""),
    (("aa", "aa"),             "aa"),
    (("bba", "ab"),            "ba"),
    (("cabwefgewcwaefgcf", "cae"), "cwae"),
]


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = min_window(*args)
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [06] Case {i}: FAIL | input={args} | expected={expected!r} | got={result!r}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
