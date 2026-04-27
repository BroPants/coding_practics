import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import daily_temperatures

CASES = [
    ([73,74,75,71,69,72,76,73],             [1,1,4,2,1,1,0,0]),
    ([30,40,50,60],                          [1,1,1,0]),
    ([30,60,90],                             [1,1,0]),
    ([90,80,70,60],                          [0,0,0,0]),
    ([89,62,70,58,47,47,46,76,100,70],       [8,1,5,4,3,2,1,1,0,0]),
]


def run_tests():
    passed = 0
    for i, (temps, expected) in enumerate(CASES, 1):
        result = None
        try:
            result = daily_temperatures(temps[:])
            ok = result == expected
        except Exception as e:
            result, ok = f"ERROR: {e}", False
        if ok:
            passed += 1
        else:
            print(f"    [15] Case {i}: FAIL | input={temps} | expected={expected} | got={result}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
