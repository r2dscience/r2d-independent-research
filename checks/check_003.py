"""Finite checks for R²D Evaluation 003. Run with Python 3.9+ and no packages."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, prod

if not __debug__:
    raise SystemExit("Run without -O, since these checks use assertions.")


def marks():
    for k in range(2, 9):
        for m in range(1, 5):
            readings = Counter(tuple((b - a[0]) % k for b in a[1:])
                               for a in product(range(k), repeat=m))
            assert len(readings) == k**(m-1) and set(readings.values()) == {k}
    print("§§2,6  Clocks K=2..8, occupied roles 1..4: all fibers have K representatives.")


def norm(z):
    # Only exact small Gaussian integers are used. No square roots or tolerances.
    return int(z.real)**2 + int(z.imag)**2


def hopf():
    values = [complex(x, y) for x, y in product(range(-2, 3), repeat=2)]
    points = [(a, b) for a, b in product(values, repeat=2) if a or b]
    images = []
    for a, b in points:
        h = 2*a.conjugate()*b
        height = norm(a)-norm(b)
        total = norm(a)+norm(b)
        assert 2*a*b.conjugate() == h.conjugate()
        assert norm(h) + height**2 == total**2
        images.append((h, height))
    # Unnormalized maps include the total count. Equal norms and collinearity
    # are exactly equality up to a common phase, including when a or b is zero.
    for i, (a, b) in enumerate(points):
        for j, (c, d) in enumerate(points):
            same = a*d == b*c and norm(a)+norm(b) == norm(c)+norm(d)
            assert (images[i] == images[j]) == same
    print(f"§2     {len(points)} marked pairs: reflection and common phase checked on all ordered comparisons.")
    for b, expected in [(1+1j, (5, 1)), (1-1j, (1, 5))]:
        a = 2
        assert (norm(a), norm(b)) == (4, 2)
        assert tuple(F(norm(a+s*b), 2) for s in [1, -1]) == (5, 1)
        assert tuple(F(norm(a+s*b), 2) for s in [-1j, 1j]) == expected
    print("§7     Z=(4,2), X=(5,1) for both. Y=(5,1) or (1,5).")


def caps():
    def f(x, k, samples):
        return x+(k-1)*x*prod((x-s)/(1-s) for s in samples)

    half = F(1, 2)
    for k in range(-10, 11):
        for size in range(2, 33):
            labels = {k*i % size for i in range(size)}
            assert len(labels) == size // gcd(size, k)
        for samples in [(), (half,), (F(1, 5), F(2, 7), half, F(6, 7))]:
            assert f(F(0), k, samples) == 0 and f(F(1), k, samples) == k
            assert all(f(s, k, samples) == s for s in samples)
        assert f(F(1, 4), k, (half,)) == F(3-k, 8)
        # For the equator family the derivative is linear, hence its
        # maximum absolute value is at an endpoint.
        bound = max(abs(2-k), abs(3*k-2))
        steps = 2*bound+1
        assert F(bound, steps) < half
        phases = [f(F(j, steps), k, (half,)) % 1 for j in range(steps+1)]
        increments = [(y-x+half) % 1-half for x, y in zip(phases, phases[1:])]
        assert max(map(abs, increments)) < half and sum(increments) == k
    print("§§4,5  Winding -10..10: finite labels, sampled caps and unwrapping agree.")


def masks():
    for m in range(1, 9):
        w, d = set(), set()
        for i,j,k,l in product(range(m), repeat=4):
            entry = ((i,j),(k,l))
            if i+j == k+l:
                w.add(entry)
            if sorted((i,j)) == sorted((k,l)):
                d.add(entry)
        assert d <= w
        assert 3*len(w) == 2*m**3+m
        assert len(d) == 2*m**2-m and len(w-d) == 4*comb(m,3)
        if m == 3:
            assert w-d == {((0,2),(1,1)), ((2,0),(1,1)),
                           ((1,1),(0,2)), ((1,1),(2,0))}
            print(f"§9     3 modes: {len(w)} W, {len(d)} D, {len(w-d)} W only, {m**4-len(w)} neither.")
    print("§9     Entry formulas agree for m=1..8.")


def projection():
    # On a matrix unit |u><v| diagonal projectors act by two indicators.
    # Testing all matrix units is sufficient by linearity.
    words = list(product(range(3), repeat=2))
    P = {u for u in words if sum(u) == 2}
    Q = {(1, 1)}
    R = P - Q
    lost = set()
    for u, v in product(words, repeat=2):
        full = int(u in P and v in P)
        split = int(u in Q and v in Q) + int(u in R and v in R)
        cross = int(u in Q and v in R) + int(u in R and v in Q)
        assert full == split + cross
        assert (u == v)*full == (u == v)*split
        if full != split:
            lost.add((u, v))
    assert lost == {(u, v) for u, v in product(words, repeat=2)
                    if sum(u) == sum(v) and sorted(u) != sorted(v)}
    print("§9     Sector projections: equal traces on 81 matrix units. Four cross terms differ.")


def phase_average(left, right, draws):
    # A fifth-root histogram is exact for these words. Each exponent is
    # linear in uniform residues. It is identically zero or uniform mod 5.
    hist = Counter((sum(t[j] for j in left)-sum(t[j] for j in right)) % 5
                   for t in draws)
    if hist == {0: len(draws)}:
        return 1
    assert hist == {j: len(draws)//5 for j in range(5)}
    return 0


def joint_test():
    ensembles = {"W": [(0, j, (2*j)%5) for j in range(5)],
                 "D": list(product(range(5), repeat=3))}
    for name, draws in ensembles.items():
        for length in (1, 2):
            words = list(product(range(3), repeat=length))
            for u, v in product(words, repeat=2):
                expected = sum(u) == sum(v) if name == "W" else sorted(u) == sorted(v)
                observed = phase_average(u, v, draws)
                assert observed == expected
                if length == 1:
                    assert observed == (u == v)
        gamma = phase_average((0, 2), (1, 1), draws)
        plus, minus = (F(1+s*gamma, 9) for s in (1, -1))
        other = 1-plus-minus
        assert (plus, minus, other) == ((F(2,9),0,F(7,9)) if name == "W"
                                         else (F(1,9),F(1,9),F(7,9)))
        balanced = F(1+gamma, 2)
        assert balanced == plus/(plus+minus)
        print(f"§§8–12 {name}: (+,-,other) = ({plus},{minus},{other}). Balanced pair P(+) = {balanced}.")
        # Independent draws for the two systems in the same run.
        assert phase_average((0,), (1,), draws)*phase_average((2,), (1,), draws) == 0


def first_collision(a, b, c):
    # Each histogram is one D class. W groups classes by total winding.
    for r in range(1, c-a+1):
        seen = set()
        for i in range(r+1):
            for j in range(r+1-i):
                total = i*a+j*b+(r-i-j)*c
                if total in seen:
                    return r
                seen.add(total)
    raise AssertionError("No collision found")


def threshold():
    triples = list(combinations(range(-3, 7), 3))
    for a,b,c in triples:
        assert first_collision(a,b,c) == (c-a)//gcd(b-a,c-b)
    assert first_collision(0,1,2) == 2 and first_collision(0,1,3) == 3
    print(f"§10    First separation agrees on {len(triples)} winding triples. 012 needs 2 systems, 013 needs 3.")


def orders():
    def scores(beta):
        return dict(A=0, B=1-2*beta, C=1+2*beta)
    for num, order in zip((-3,-1,1,3), ("CAB","ACB","ABC","BAC")):
        t = scores(F(num,4))
        assert "".join(sorted(t, key=t.get)) == order and t["B"]+t["C"] == 2
    for num, (a,b) in zip((-1,0,1), ("AC","BC","AB")):
        t = scores(F(num,2))
        assert t[a] == t[b] and len(set(t.values())) == 2
    beta = F(3,5)
    assert 1/(1+beta**2) == F(25,34) and 1/(1-beta**2) == F(25,16)
    print("§11    Three flashes: CAB, ACB, ABC, BAC. All three ties and both squared clock factors agree.")


if __name__ == "__main__":
    for check in (marks, hopf, caps, masks, projection, joint_test, threshold, orders):
        check()
    print("All finite checks passed.")
