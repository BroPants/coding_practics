import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from solution import MyQueue

# Each case: list of ops
# op = ("push", x) | ("pop", expected) | ("peek", expected) | ("empty", expected)
CASES = [
    [
        ("push", 1),
        ("push", 2),
        ("peek", 1),
        ("pop", 1),
        ("empty", False),
    ],
    [
        ("push", 1),
        ("pop", 1),
        ("empty", True),
    ],
    [
        ("push", 1),
        ("push", 2),
        ("push", 3),
        ("pop", 1),
        ("peek", 2),
        ("empty", False),
        ("pop", 2),
        ("pop", 3),
        ("empty", True),
    ],
]


def _run_case(ops):
    q = MyQueue()
    for op in ops:
        if op[0] == "push":
            q.push(op[1])
        elif op[0] == "pop":
            got = q.pop()
            if got != op[1]:
                return False, f"pop() expected {op[1]}, got {got}"
        elif op[0] == "peek":
            got = q.peek()
            if got != op[1]:
                return False, f"peek() expected {op[1]}, got {got}"
        elif op[0] == "empty":
            got = q.empty()
            if got != op[1]:
                return False, f"empty() expected {op[1]}, got {got}"
    return True, None


def run_tests():
    passed = 0
    for i, ops in enumerate(CASES, 1):
        try:
            ok, msg = _run_case(ops)
        except Exception as e:
            ok, msg = False, f"ERROR: {e}"
        if ok:
            passed += 1
        else:
            print(f"    [20] Case {i}: FAIL | {msg}")
    return passed, len(CASES)


if __name__ == "__main__":
    p, t = run_tests()
    print(f"Passed: {p}/{t}")
