import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import LRUCache

# Each case: (capacity, list of ops)
# op = ("get", key, expected_return) | ("put", key, value)
CASES = [
    (2, [
        ("put", 1, 1),
        ("put", 2, 2),
        ("get", 1, 1),
        ("put", 3, 3),
        ("get", 2, -1),
        ("put", 4, 4),
        ("get", 1, -1),
        ("get", 3, 3),
        ("get", 4, 4),
    ]),
    (1, [
        ("put", 2, 1),
        ("get", 2, 1),
        ("put", 3, 2),
        ("get", 2, -1),
        ("get", 3, 2),
    ]),
    (2, [
        ("put", 2, 1),
        ("put", 1, 1),
        ("put", 2, 3),
        ("put", 4, 1),
        ("get", 1, -1),
        ("get", 2, 3),
    ]),
]


def _run_case(capacity, ops):
    cache = LRUCache(capacity)
    for op in ops:
        if op[0] == "put":
            cache.put(op[1], op[2])
        else:
            got = cache.get(op[1])
            if got != op[2]:
                return False, f"get({op[1]}) expected {op[2]}, got {got}"
    return True, None


def run_tests():
    passed = 0
    for i, (cap, ops) in enumerate(CASES, 1):
        result = None
        try:
            ok, msg = _run_case(cap, ops)
        except Exception as e:
            ok, msg = False, f"ERROR: {e}"
        if ok:
            passed += 1
        else:
            print(f"    [19] Case {i}: FAIL | capacity={cap} | {msg}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
