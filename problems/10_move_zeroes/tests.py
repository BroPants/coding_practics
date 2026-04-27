import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import move_zeroes

CASES = [
    ([0, 1, 0, 3, 12],  [1, 3, 12, 0, 0]),
    ([0],               [0]),
    ([1],               [1]),
    ([0, 0, 1],         [1, 0, 0]),
    ([1, 0, 0, 2],      [1, 2, 0, 0]),
    ([1, 2, 3],         [1, 2, 3]),
]


def run_tests():
    passed = 0
    for i, (nums, expected) in enumerate(CASES, 1):
        test_nums = nums[:]
        result = None
        try:
            move_zeroes(test_nums)
            ok = test_nums == expected
            result = test_nums
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [10] Case {i}: FAIL | input={nums} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
