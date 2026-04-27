import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import group_anagrams

CASES = [
    (
        (["eat", "tea", "tan", "ate", "nat", "bat"],),
        [["eat", "tea", "ate"], ["tan", "nat"], ["bat"]],
    ),
    (
        ([""],),
        [[""]],
    ),
    (
        (["a"],),
        [["a"]],
    ),
    (
        (["ab", "ba", "abc", "cba", "bca"],),
        [["ab", "ba"], ["abc", "cba", "bca"]],
    ),
]


def _normalize(groups):
    return sorted(tuple(sorted(g)) for g in groups)


def run_tests():
    passed = 0
    for i, (args, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = group_anagrams(*args)
            ok = _normalize(result) == _normalize(expected)
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [02] Case {i}: FAIL | input={args} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
