"""Exact finite checks for R²D Evaluation 004. Python 3.9+, no packages."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import comb

if not __debug__:
    raise SystemExit("Run Python with assertions enabled.")

# Row-major matrices. Entries of every product are 0, ±1 or ±i.
# Small Gaussian integers here are represented exactly by Python complex.
I = (1, 0, 0, 1)
A = (0, -1j, -1j, 0)
B = (0, -1, 1, 0)
gate = {"A": A, "B": B}


def mul(g, h):
    a, b, c, d = g
    x, y, z, t = h
    return (a*x+b*z, a*y+b*t, c*x+d*z, c*y+d*t)


def exchange(w):
    return w.translate(str.maketrans("AB", "BA"))


def clock_keys(w):
    # Upper triangular data (up to conjugation) after dividing out the same
    # site amplitudes for all words. Both keys use twice the normalized value.
    fixed, moving = [], []
    for start in range(len(w)):
        interval = I
        for end in range(start, len(w)):
            interval = mul(gate[w[end]], interval)
            trace = interval[0]+interval[3]
            fixed.append(trace)
            moving.append(interval[0])
            if end == start+1:
                pair = w[start:end+1]
                assert trace == (-2 if pair[0] == pair[1] else 0)
                assert interval[0] == {"AA": -1, "BB": -1, "AB": 1j, "BA": -1j}[pair]
    return tuple(fixed), tuple(moving)


def classify():
    for k in range(1, 11):
        fixed, moving = defaultdict(set), defaultdict(set)
        for letters in product("AB", repeat=k):
            w = "".join(letters)
            a, b = clock_keys(w)
            fixed[a].add(w)
            moving[b].add(w)
        assert len(fixed) == 2**(k-1)
        assert all(len(c) == 2 and exchange(next(iter(c))) in c for c in fixed.values())
        assert len(moving) == 2**k-1
        assert [c for c in moving.values() if len(c)>1] == [{"A"*k, "B"*k}]
    print("§§4,6  All 2,046 binary words of lengths 1..10: fixed and moving classes agree.")


def balanced():
    count = 0
    for m in range(1, 9):
        n = comb(2*m, m)
        # Chronological reference A^m B^m acts as B^m A^m:
        # I for even m, BA = diag(i,-i) for odd m.
        reference = mul(B, A) if m%2 else I
        signs, joint = Counter(), set()
        sign_neighbours = defaultdict(set)
        for occupied in combinations(range(2*m), m):
            word = "".join("A" if j in occupied else "B" for j in range(2*m))
            count += 1
            u = I
            for letter in word:
                u = mul(gate[letter], u)
            sign = 1 if u == reference else -1
            assert u == tuple(sign * e for e in reference)
            inversions = sum(j-rank for rank, j in enumerate(occupied))
            assert sign == (-1)**inversions
            signs[sign] += 1
            # Equal/different report, carried across all successive positions.
            pattern = tuple(a==b for a,b in zip(word, word[1:]))
            sign_neighbours[pattern].add(sign)
            joint.add((sign, pattern))
        diff = 0 if m % 2 else comb(m, m//2)
        assert signs[1]-signs[-1] == diff and sum(signs.values()) == n
        assert len(sign_neighbours) == n//2
        assert len(joint) == (n if m%2 else n//2)
        # In the incidence graph the two signs are connected exactly if
        # they have a common neighbor. Both signs occur for m>=1.
        common = 1 if any(len(s)>1 for s in sign_neighbours.values()) else 2
        assert common == (1 if m%2 else 2)
        if m <= 3:
            print(f"§5     m={m}: signs {signs[1]} and {signs[-1]}, "
                  f"common {common}, joint {len(joint)}, words {n}.")
    print(f"§§2,5  {count:,} balanced words through length 16 checked.")


def signals():
    for k in range(2, 65):
        for r in range(1, k):
            # Unnormalized binomial weights with common denominator k**k.
            w = [comb(k,j)*r**j*(k-r)**(k-j) for j in (r-1,r,r+1)]
            assert w[1]*(k+1) >= k**k
            assert min(w[0],w[2])*2 >= w[1] >= max(w[0],w[2])
            assert 4*w[0]*w[2]*(k+1)**2 >= (k**k)**2
    for n in range(21):
        x = F(n,20)
        probs = [comb(4,j)*x**j*(1-x)**(4-j) for j in range(5)]
        assert sum(probs)==1 and probs[1]*probs[3] == (4*x*x*(1-x)**2)**2
        for t in range(11):
            visibility = abs(2*F(t,10)-1)
            success = F(1,2) + visibility*2*x*x*(1-x)**2
            assert success <= F(1,2)+visibility/8
    print("§§7,8  Exact two-site bounds through K=64 and mixture/time grids checked.")


def one_class(s, spectrum):
    d = len(spectrum)
    q, h = divmod(d, s)
    best = sum(spectrum[:q], F(0)) + (spectrum[q]*h/s if h else 0)
    assert best == sum(sorted(list(spectrum)*s, reverse=True)[:d])/s
    assert (best == 1) == (s*sum(x>0 for x in spectrum) <= d)
    return best


def bath():
    for weights in [(1,), (1,0), (2,1), (1,1,1), (6,3,2,1), (6,3,1,0,0)]:
        spectrum = tuple(F(v, sum(weights)) for v in weights)
        for s in range(1, 13):
            one_class(s, spectrum)
    print("§9     Six bath spectra and class sizes 1..12: rank and weight tests agree.")
    # Exhaustive two-level bath permutations. Report rows are numbered 0..k-1.
    # Store counts by input bath level. The numbers are turned into exact
    # probabilities only after the permutations have been enumerated.
    trials = 0
    for sizes in [(1,), (2,), (3,), (2,1), (1,1,1), (3,1), (2,2), (4,), (2,1,1)]:
        n,k = sum(sizes),len(sizes)
        b = sum(s>1 for s in sizes)
        target = [j for j,s in enumerate(sizes) for _ in range(s)]
        stats = set()
        for dest in permutations(range(2*n)):
            trials += 1
            g = sum(dest[2*i]//2 == y for i,y in enumerate(target))
            e = sum(dest[2*i+1]//2 == y for i,y in enumerate(target))
            jumps = sum(dest[2*i]%2 for i in range(n))
            stats.add((g,e,jumps))
        for p in (F(1,2),F(2,3),F(4,5),F(1)):
            gain = (2*p-1)/n
            outcomes = {((g*p+e*(1-p))/n, j*gain) for g,e,j in stats}
            upper = F(k,n)+b*gain
            for prob,cost in outcomes:
                assert prob <= min(F(k,n)+cost, upper)
            for j in range(b+1):
                assert (F(k,n)+j*gain, j*gain) in outcomes
            assert max(x for x,_ in outcomes) == upper
    print(f"§10    {trials:,} permutations over nine partitions and four bath preparations checked.")
    p = F(2,3)
    for sizes, expected in [((6,),F(2,9)),((4,2),F(4,9)),((2,2,2),F(2,3)),
                            ((1,)*6,F(1)),((3,1),F(7,12)),((2,2),F(2,3)),
                            ((3,),F(4,9)),((2,1),F(7,9)),((1,1,1),F(1))]:
        assert sum(s*one_class(s,(p,1-p)) for s in sizes)/sum(sizes) == expected


def capture():
    labels = [Counter() for _ in range(3)]
    for i in range(-20,21):
        s = F(i,20)
        j1,j2 = (s-1)/2,(s+1)/2
        v1,v2 = 1+j1,-1+j2
        relative = (v1-v2)**2/4-F(1,2)
        assert relative == -F(1,4) and v1-v2 == 1
        assert v1+v2-j1-j2 == 0 and -j1-j2 == -s
        kinetic = (j1*j1+j2*j2)/2
        internal = (1-s*s)/2
        assert kinetic+internal == (3-s*s)/4 and internal>=0
        assert (v1*v1+v2*v2)/2+kinetic+internal == 1
        assert (v1-j1-v2+j2)/2 == 1
        if i in (-20,0,20):
            for classes,value in zip(labels, (relative, kinetic+internal,-s)):
                classes[value] += 1
    assert [sorted(c.values()) for c in labels] == [[3],[1,2],[1,1,1]]
    print("§11    41 impulses: energy, linear and angular momentum checked. Three report counts agree.")


if __name__ == '__main__':
    for test in (classify, balanced, signals, bath, capture):
        test()
    print("All exact finite checks passed.")
