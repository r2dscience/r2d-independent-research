"""Finite checks for the series introduction. Python 3.9+, standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import log2

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

jobs = list(product(("East", "West"), (1, 2)))


def entropy(values):
    """Shannon entropy in bits under equal weights on the four requests."""
    probabilities = (n / len(values) for n in Counter(values).values())
    return -sum(p * log2(p) for p in probabilities)


def shared(x, y):
    return entropy(x) + entropy(y) - entropy(list(zip(x, y)))


def best_success(required, signal):
    """Enumerate all decisions based on one observed signal, including ties."""
    messages, actions = sorted(set(signal)), sorted(set(required))
    successes = []
    for choices in product(actions, repeat=len(messages)):
        decision = dict(zip(messages, choices))
        successes.append(sum(decision[s] == a for a, s in zip(required, signal)))
    return Fraction(max(successes), len(required))


line = [j[0] for j in jobs]
valve = [j[1] for j in jobs]
universal = ["one kit"] * len(jobs)
assert entropy(jobs) == 2
assert entropy(line) == 1
for which in set(line):
    assert entropy([v for branch, v in jobs if branch == which]) == 1

for name, signal, kit_bits, rate in [
    ("line", line, 1, Fraction(1)),
    ("valve number", valve, 0, Fraction(1, 2)),
]:
    assert shared(jobs, signal) == 1
    assert shared(line, signal) == kit_bits
    assert best_success(line, signal) == rate
    assert shared(universal, signal) == 0
    assert best_success(universal, signal) == 1
    print(f"Signal = {name}. Request: 1 bit. Kit: {kit_bits} bit(s). Best success: {rate}.")

pairs = {frozenset(p) for p in combinations("ABCD", 2)}
splits = {frozenset((p, frozenset("ABCD") - p)) for p in pairs}
assert (len(pairs), len(splits)) == (6, 3)
print("With a universal kit, no advance distinction is needed to prepare.")
print("Four places: six pairs and three complementary pairings.")
