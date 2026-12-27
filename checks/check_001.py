"""Reproduce the finite checks for R²D Evaluation 001. Run without -O."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb, factorial


def pi_bounds(m):
    upper = F(16**m, m * comb(2*m, m)**2)
    return upper * (1 - F(1, 4*m)), upper


def rotations(m):
    # Each word of length 2m+1 contains m+1 plus signs. The rest are minus.
    length = 2*m + 1
    unseen = set()
    for subset in combinations(range(length), m + 1):
        unseen.add(tuple(int(i in subset) for i in range(length)))
    n_classes = 0
    while unseen:
        word = next(iter(unseen))
        orbit = {word[i:] + word[:i] for i in range(length)}
        assert len(orbit) == length and orbit <= unseen
        assert sum(w[-1] for w in orbit) == m+1
        unseen.difference_update(orbit)
        n_classes += 1
    assert (m+1)*n_classes == comb(2*m, m)
    assert m*n_classes == comb(2*m, m+1)
    return n_classes


def encode(word):
    # The extra symbol, written as a star in the text, is zero here.
    pos = tuple(i for i, a in enumerate(word, 1) if a == 0)
    return pos + tuple(a for a in word if a), len(pos)


def decode(record, k):
    pos = set(record[:k])
    tail = iter(record[k:])
    return tuple(0 if i in pos else next(tail)
                 for i in range(1, len(record)+1))


def check_cuts(m):
    totals = [0]*(m+1)
    for record in product(range(1, m+1), repeat=m):
        for k in range(m+1):
            if k >= 2 and record[k-2] >= record[k-1]:
                break
            totals[k] += 1
            assert encode(decode(record, k)) == (record, k)
    for word in product(range(m+1), repeat=m):
        assert decode(*encode(word)) == word
    for k in range(m+1):
        assert totals[k] == comb(m, k)*m**(m-k)
        if k < m:
            assert F(totals[k+1], totals[k]) == F(m-k, m*(k+1))
    ratio = F(sum(totals), m**m)
    assert ratio == F(comb(2*m, m), comb(2*m, m+1))**m
    return totals, ratio


def equal_ranks(n):
    prior = 0
    successful = 0
    for order in permutations(range(n)):
        if tuple(x for x in order if x != n-1) == tuple(range(n-1)):
            prior += 1
            successful += order == tuple(range(n))
    assert prior == n and successful == 1
    assert F(successful, factorial(n)) == F(1, factorial(n))


def joint_counts(q):
    # Enumerate the complete catalogs only for the small cases.
    if q <= 3:
        unrestricted = list(product(range(q), repeat=6))
        for rule in (None, 0, 1):
            records = [w for w in unrestricted
                       if rule is None or sum(w) % q == rule]
            for i in range(6):
                counts = Counter(w[:i] + w[i+1:] for w in records)
                assert len(counts) == q**5
                assert set(counts.values()) == {q if rule is None else 1}
            assert F(int((0,)*6 in records), len(records)) == {
                None: F(1, q**6), 0: F(1, q**5), 1: F(0)}[rule]
    # At fixed sum, five specified labels determine the last by subtraction.
    assert F(q, q**6) == F(1, q**5)
    return F(1, q**6), F(1, q**5), F(0)


def main():
    if not __debug__:
        raise RuntimeError("Please enable assertions.")
    assert pi_bounds(2) == (F(28, 9), F(32, 9))
    for m in range(1, 101):
        lo, hi = pi_bounds(m)
        nl, nh = pi_bounds(m+1)
        assert lo < nl < nh < hi
        assert nh == hi * (1-F(1, (2*m+1)**2))
        assert nl-lo == hi / (4*m*(2*m+1)**2)
    assert encode((3, 0, 1, 0)) == ((2, 4, 3, 1), 2)
    for m in range(1, 7):
        classes = rotations(m)
        totals, ratio = check_cuts(m)
        print(f"m={m}   cyclic classes={classes}   cuts={totals}   mean={ratio}")
    for n in range(2, 9):
        equal_ranks(n)
    for q in (2, 3, 720):
        print(f"q={q}   six zeros:", *(str(a) for a in joint_counts(q)))
    # Use the rounded half-Planck mass quoted on p. 22, in GeV/c².
    scale = F(61*10**17, 720**6)
    assert round(scale) == 44
    print(f"Paper's rounded mass scale times 720^-6 = {float(scale):.3f} GeV/c²")
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
