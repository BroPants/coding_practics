#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run all Python coding solutions and report pass rates.

Usage:
  python run_tests.py           # run all 20 problems
  python run_tests.py 01        # run only problems matching prefix "01"
"""
import os
import sys
import importlib.util
import traceback

# Fix Windows GBK terminal encoding
if sys.stdout.encoding and sys.stdout.encoding.lower() in ('gbk', 'gb2312', 'cp936'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

PROBLEMS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "problems")


def load_and_run(prob_dir: str):
    tests_path = os.path.join(PROBLEMS_DIR, prob_dir, "tests.py")
    if not os.path.exists(tests_path):
        return None
    # Clear cached 'solution' so each problem loads its own solution.py
    sys.modules.pop('solution', None)

    spec = importlib.util.spec_from_file_location(f"{prob_dir}.tests", tests_path)
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
        return mod.run_tests()
    except Exception:
        traceback.print_exc()
        return (0, 1)


def main():
    prefix = sys.argv[1] if len(sys.argv) > 1 else None
    dirs = sorted(
        d for d in os.listdir(PROBLEMS_DIR)
        if os.path.isdir(os.path.join(PROBLEMS_DIR, d))
    )
    if prefix:
        dirs = [d for d in dirs if d.startswith(prefix)]

    print(f"\n  {'Problem':<46} {'Result':>6}   Status")
    print("  " + "-" * 62)

    total_passed = 0
    total_tests = 0

    for d in dirs:
        result = load_and_run(d)
        if result is None:
            continue
        passed, total = result
        mark = "O" if passed == total else "X"
        status = "PASS" if passed == total else "FAIL"
        print(f"  {mark} {d:<45} {passed:>2}/{total:<2}   {status}")
        total_passed += passed
        total_tests += total

    print("  " + "-" * 62)
    pct = total_passed / total_tests * 100 if total_tests else 0.0
    print(f"  {'TOTAL':<47} {total_passed:>2}/{total_tests:<2}   ({pct:.1f}%)\n")


if __name__ == "__main__":
    main()
