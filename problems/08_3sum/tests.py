import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import three_sum

CASES = [
    ([-1, 0, 1, 2, -1, -4],  [[-1, -1, 2], [-1, 0, 1]]),
    ([0, 1, 1],               []),
    ([0, 0, 0],               [[0, 0, 0]]),
    ([],                      []),
    ([-2, 0, 0, 2, 2],        [[-2, 0, 2]]),
    ([-4, -2, -2, -2, 0, 1, 2, 2, 2, 3, 3, 4, 4, 6, 6],
     [[-4, -2, 6], [-4, 0, 4], [-4, 1, 3], [-4, 2, 2],
      [-2, -2, 4], [-2, 0, 2]]),
]


def _normalize(triplets):
    return sorted(tuple(sorted(t)) for t in triplets)


def run_tests():
    passed = 0
    for i, (nums, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = three_sum(nums[:])
            ok = _normalize(result) == _normalize(expected)
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [08] Case {i}: FAIL | input={nums} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
