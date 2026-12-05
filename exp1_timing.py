"""
Experiment 1 — P vs NP, hands-on timing
Question: why does brute force blow up, while checking an answer stays fast?

Problem used: subset sum.
  Given numbers, is there a subset that adds up to a target?
  - Finding one by trying every subset: 2^n tries (exponential).
  - Checking a proposed subset: just add its numbers, O(n) (fast).

This does NOT prove P != NP. It only shows the gap in practice
for small n, which is the intuition behind the question.

Run: python3 exp1_timing.py
"""

import itertools
import random
import time

random.seed(7)


def brute_force_subset_sum(numbers, target):
    """Try every subset. Return one that sums to target, or None."""
    n = len(numbers)
    for r in range(n + 1):
        for combo in itertools.combinations(numbers, r):
            if sum(combo) == target:
                return combo
    return None


def check_subset(numbers, subset, target):
    """Check a proposed answer. Fast: just add it up."""
    return sum(subset) == target


def main():
    print("Subset sum: brute force (finding) vs checking (verifying)")
    print("n = number of items, 2^n = subsets tried in the worst case")
    print()

    for n in [10, 14, 18, 20, 22, 24]:
        numbers = [random.randint(1, 50) for _ in range(n)]
        # Impossible target (more than the total sum), so brute force
        # must try EVERY subset before it can say "no". That is the
        # worst case, and the one that shows the exponential blow-up.
        target = sum(numbers) + 1

        start = time.perf_counter()
        found = brute_force_subset_sum(numbers, target)
        elapsed = time.perf_counter() - start

        # Checking a proposed answer, timed separately: take any
        # subset and just add it up. That stays fast at any n.
        proposed = numbers[: n // 3]
        check_start = time.perf_counter()
        ok = check_subset(numbers, proposed, target)
        check_elapsed = time.perf_counter() - check_start

        print(
            f"n={n:2d}  2^n={2**n:>8,}  "
            f"find: {elapsed:8.4f}s  "
            f"check: {check_elapsed:.6f}s  "
            f"found={found is not None} proposed-sums-to-target={ok}"
        )

    print()
    print("Contrast, a polynomial-time job for the same n:")
    for n in [10, 100, 1000, 10000]:
        numbers = [random.randint(1, 50) for _ in range(n)]
        start = time.perf_counter()
        numbers.sort()
        elapsed = time.perf_counter() - start
        print(f"  sort n={n:5d}: {elapsed:.6f}s")


if __name__ == "__main__":
    main()
