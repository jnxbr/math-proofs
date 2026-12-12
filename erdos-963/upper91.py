"""Exact, standard-library check for the 91-point obstruction in Erdős #963."""
from collections import Counter
from itertools import combinations


def distinct_sevens(pool):
    """Bit i marks a reachable sum i; adding x shifts that same bitset by x."""
    def extend(start, chosen, sums):
        needed = 7 - len(chosen)
        if needed == 0:
            yield chosen
            return
        for i in range(start, len(pool) - needed + 1):
            x = pool[i]
            translated = sums << x
            if (sums & translated) == 0:
                yield from extend(i + 1, chosen + (x,), sums | translated)

    yield from extend(0, (), 1)


def main():
    universe = tuple(range(1, 48))
    sevens = list(distinct_sevens(universe))
    counts = Counter((40 in s, 45 in s) for s in sevens)
    if counts != {(True, False): 7, (False, True): 9, (True, True): 9}:
        raise SystemExit("Incorrect census of seven-element sets")
    # Independent check of the actual 128 sums for each reported seven.
    for s in sevens:
        sums = [0]
        for x in s:
            sums += [i + x for i in sums]
        if len(set(sums)) != 128:
            raise SystemExit("A claimed seven has a repeated subset sum")
    hitters = [
        (a, b) for a, b in combinations(universe, 2)
        if all(a in s or b in s for s in sevens)
    ]
    if hitters != [(40, 45)]:
        raise SystemExit("Incorrect hitting-pair census")
    retained = tuple(i for i in universe if i not in (40, 45))
    signed = {0, *retained, *(-i for i in retained)}
    if len(signed) != 91 or next(distinct_sevens(retained), None) is not None:
        raise SystemExit("The claimed signed witness failed")
    print("25 sevens: 7 only 40, 9 only 45, 9 both")
    print("{40, 45} is the unique hitting pair among 1,081")
    print("91 integers; no seven has distinct subset sums")


if __name__ == "__main__":
    main()
