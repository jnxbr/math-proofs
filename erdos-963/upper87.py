#!/usr/bin/env python3
"""Verify the upper witness for f(87) using exact integer bitsets."""
def has_distinct_sums(k, cap, first=1, occupied=1):
    if k == 0:
        return True
    for x in range(first, cap-k+2):
        shifted = occupied << x
        if not (occupied & shifted) and has_distinct_sums(k-1, cap, x+1, occupied | shifted):
            return True
    return False

assert not has_distinct_sums(7, 43)
assert has_distinct_sums(7, 44)
print("PASS: seven distinct-sum weights cannot fit in 1..43, but can fit in 1..44")
