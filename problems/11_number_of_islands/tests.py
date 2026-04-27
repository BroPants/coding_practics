import sys, os, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import num_islands

CASES = [
    (
        [["1","1","1","1","0"],
         ["1","1","0","1","0"],
         ["1","1","0","0","0"],
         ["0","0","0","0","0"]],
        1,
    ),
    (
        [["1","1","0","0","0"],
         ["1","1","0","0","0"],
         ["0","0","1","0","0"],
         ["0","0","0","1","1"]],
        3,
    ),
    ([["1"]], 1),
    ([["0"]], 0),
    ([["1","0"],["0","1"]], 2),
    (
        [["1","1","1"],
         ["0","1","0"],
         ["1","1","1"]],
        1,
    ),
]


def run_tests():
    passed = 0
    for i, (grid, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = num_islands(copy.deepcopy(grid))
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [11] Case {i}: FAIL | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
