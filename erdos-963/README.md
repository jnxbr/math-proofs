# Erdős #963: exactly six for 58–91 elements

For a finite real set A, let d(A) be the largest size of a subset with all ordinary subset sums distinct. Let f(n) be the minimum d(A) over sets of n distinct real numbers. Then f(n)=6 for 58 ≤ n ≤ 91. The full conjecture is open.

## Lower bound at 58

Replace A by the set of its positive magnitudes, ignoring zero. Changing signs preserves whether a subset is dissociated. Each positive magnitude accounts for at most two members of A, plus possibly zero. The [proof bundle](Erdos-963-64-case-proof.zip) gives a positive integer realization preserving all ternary relations. Divide out the common power of two.

If d(A) ≤ 5, the odd part has size at most 14 by the bundle's exact odd-15 certificate. The even part has dimension at most four, since an odd element would extend any dissociated five-element even subset. The prior [positive dimension-four bound](https://erdosproblems.ai/wiki/research/erdos_963/congruence_extension) is 14. Hence the positive part has at most 28 elements and |A| ≤ 57. The original bundle uses the weaker even bound 15; the replacement above is why the headline improves to 58 without changing that certificate.

## Upper bound at 87

Take the integers from −43 to 43. A dissociated subset contains neither zero nor an opposite-sign pair. Flipping individual signs preserves dissociation, so a dissociated seven would give seven different positive integers at most 43 with distinct subset sums. The [classical minimum largest integer for seven is 44](https://www.matpic.com/essays/numbers-whose-subset-sums-all-differ/). The included `upper87.py` reproduces this endpoint directly.


## Upper bound at 91

Take all integers from −47 to 47 except ±40 and ±45. There are 91 remaining. A subset containing zero or both signs of a magnitude has a repeated subset sum. Flipping a sign translates the set of subset sums, so any dissociated seven would give seven distinct magnitudes from `{1, …, 47} \ {40, 45}`.

Run `python3 upper91.py` for the exact check. In `{1, …, 47}` there are 25 dissociated sets of seven: 7 contain only 40, 9 contain only 45, and 9 contain both. Testing all 1,081 pairs of magnitudes shows that `{40, 45}` is the only pair that meets every one of these sets. Removing both leaves none. The earlier 87-element construction and checker are retained above.

Extraction and replay instructions are in the bundle. A [separate exact checker](Erdos-963-Cross-Check.zip) is also provided. This is a computer-assisted finite-case result, not a Lean formalization.
