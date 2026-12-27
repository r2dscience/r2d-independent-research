"""Reproduce the conditional examples in R²D Evaluation 002. Python 3.9+, standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product
from math import cos, exp, isclose, log, pi, sin

if not __debug__:
    raise SystemExit("Run without -O so that the checks execute.")

# Real Cl(3,0). Eight entries, blade index given by the mask of ordered axes.
def basis(mask):
    return tuple(int(i == mask) for i in range(8))


def plus(*args):
    return tuple(map(sum, zip(*args)))


def scale(f, x):
    return tuple(f * c for c in x)


def gp(left, right):
    out = [0] * 8
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            if a and b:
                reversals = sum(1 for p in range(3) if i & (1 << p)
                                for q in range(p) if j & (1 << q))
                out[i ^ j] += (-1)**reversals * a * b
    return tuple(out)


def rank(columns):
    # Exact column rank over Q. Each column is a tuple of coordinates.
    pivots = {}
    for column in columns:
        v = list(map(Fraction, column))
        for idx in range(len(v)):
            a = v[idx]
            if not a:
                continue
            if idx not in pivots:
                pivots[idx] = [x / a for x in v]
                break
            v = [x - a * y for x, y in zip(v, pivots[idx])]
    return len(pivots)


def factors(records, read, target):
    seen = {}
    for r in records:
        if seen.setdefault(read(r), target(r)) != target(r):
            return False
    return True


e = [basis(m) for m in (1, 2, 4)]
I = gp(gp(e[0], e[1]), e[2])
u = plus(*e)
one = basis(0)
assert I == basis(7) and gp(I, I) == scale(-1, one)
assert all(gp(I, x) == gp(x, I) and gp(x, x) == one for x in e)
for x, y, z in product([basis(m) for m in range(8)], repeat=3):
    assert gp(gp(x, y), z) == gp(x, gp(y, z))

# Proposition 002.1. Indices in this script start at zero.
ids = range(3)
cells = list(product(ids, repeat=2))
F = {(i, j): plus(e[i], gp(I, e[j])) for i, j in cells}
P = {(i, j): gp(e[i], gp(I, e[j])) for i, j in cells}


def insert(v):
    return {(i, j): gp(gp(e[i], v), gp(I, e[j])) for i, j in cells}


X = insert(u)
assert len(set(F.values())) == 9
assert Counter(P.values()) == Counter([I]*3 + e + [scale(-1, x) for x in e])
for i in ids:
    assert X[i, i] == gp(I, plus(scale(2, e[i]), scale(-1, u)))
    assert P[i, (i+1) % 3] == scale(-1, e[(i+2) % 3])
    assert P[(i+1) % 3, i] == e[(i+2) % 3]
assert factors(cells, F.get, X.get)
assert not factors(cells, P.get, X.get)
assert len({(P[c], X[c]) for c in cells}) == 9
print("002.1  Distinct F, P and (P,X): 9, 7, 9. Product fiber sizes: 3,1,1,1,1,1,1.")

# Proposition 002.2. Each permissible group is a permutation matrix.
def positions(p):
    return tuple(enumerate(p))


def code(p):
    return ''.join(str(i+1) for i in p)


def total(group, read):
    return plus(*(read[c] for c in positions(group)))


def together(partition):
    return any(p[0] == 0 and p[1] == 1 for p in partition)


def partition_tally(partition):
    return tuple(sorted(P[c] for p in partition for c in positions(p)))


partitions = [parts for parts in combinations(permutations(ids), 3)
              if {c for p in parts for c in positions(p)} == set(cells)]
expected = {
    ("123", "231", "312"): ((scale(3, I), scale(-1, u), u), ("ABC", "CAB", "BCA")),
    ("132", "213", "321"): ((I, I, I), ("ABC", "BCA", "CAB"))
}
assert len(partitions) == 2
for parts in partitions:
    key = tuple(map(code, parts))
    sums, grid = expected[key]
    assert all(grid[i][j] == letter for p, letter in zip(parts, 'ABC')
               for i, j in positions(p))
    assert all(total(p, F) == plus(u, gp(I, u)) for p in parts)
    assert tuple(total(p, P) for p in parts) == sums
    assert plus(*sums) == scale(3, I)
    assert partition_tally(parts) == tuple(sorted(P.values()))
    assert all(all(v[m] == 0 for m in (1, 2, 4)) for v in sums) == (not together(parts))
    print("002.2 ", ', '.join(key), "  Diagonal positions 1 and 2 together:", together(parts))
assert not factors(partitions, partition_tally, together)
assert factors(partitions, together, lambda p: p)

# Supplement. Independent real weights on all nine positions.
# Integer matrices have the same rank over Q and R.
Y = insert(e[0])
ranks = [rank([sum((r[c] for r in obs), ()) for c in cells])
         for obs in ((P,), (P, X), (P, X, Y))]
assert ranks == [4, 7, 9]
print("Extra  Linear ranks with zero, one and two inserted references:", ranks)

# Proposition 002.3. Check the spatial operator on the entire first-derivative
# basis. Each basis input represents derivative d_i of a single E_j or B_j.
def cross(i, j):
    if i == j:
        return scale(0, one)
    return scale(1 if (j-i) % 3 == 1 else -1, e[3-i-j])


for a, b in ((1, 0), (0, 1), (3, -2)):
    w = plus(scale(a, one), scale(b, I))
    for i, j in cells:
        curl = cross(i, j)
        div = int(i == j)
        # Negative spatial operator. Scalar and pseudoscalar terms encode
        # the divergence constraints. The other terms give the rates.
        minus_grad_E = scale(-1, gp(w, gp(e[i], e[j])))
        minus_grad_B = scale(-1, gp(w, gp(e[i], gp(I, e[j]))))
        assert minus_grad_E == plus(scale(-a*div, one), scale(-b*div, I),
                                    scale(b, curl), scale(-a, gp(I, curl)))
        assert minus_grad_B == plus(scale(b*div, one), scale(-a*div, I),
                                    scale(a, curl), scale(b, gp(I, curl)))

# Exact modal generator on the cosine and sine coefficients of h_s.
# With unit q, curl on a transverse pair is (-d_z y, d_z x, 0).
def deriv(f):
    return (f[1], -f[0])


for s in (-1, 1):
    hx, hy = (1, 0), (0, -s)
    assert (scale(-1, deriv(hy)), deriv(hx)) == (scale(s, hx), scale(s, hy))
    for a, b in ((1, 0), (0, 1), (-3, 2)):
        for x, y in ((1, 0), (0, 1), (1, 1)):
            dx, dy = s*(b*x+a*y), s*(b*y-a*x)
            # Three coefficient tests for each homogeneous quadratic in x,y.
            assert x*dx + y*dy == s*b*(x*x+y*y)
            assert x*dy - y*dx == -s*a*(x*x+y*y)
print("002.3  Exact operator, curl, squared amplitude and phase identities passed.")

# Numerical illustration only. Integrate the 2x2 equations with fourth-order
# Runge-Kutta independently of the exponential formula used for comparison.
def evolve(s, a, b, q, steps=2048):
    def rate(pair):
        x, y = pair
        return (s*q*(b*x+a*y), s*q*(b*y-a*x))
    dt = (2*pi/(abs(a)*q))/steps
    z = (1., 0.)
    for _ in range(steps):
        k1 = rate(z)
        k2 = rate(plus(z, scale(dt/2, k1)))
        k3 = rate(plus(z, scale(dt/2, k2)))
        k4 = rate(plus(z, scale(dt, k3)))
        z = plus(z, scale(dt/6, plus(k1, scale(2, k2), scale(2, k3), k4)))
    return z


for a, b, q in ((1, 0, 1), (1, log(2)/(2*pi), 1), (-2, -0.1, 3)):
    tau = 2*pi/(abs(a)*q)
    amplitudes = []
    for s in (1, -1):
        x, y = evolve(s, a, b, q)
        assert abs(y) < 1e-9 and isclose(x, exp(s*b*q*tau), rel_tol=1e-9)
        amplitudes.append((x*x+y*y)**0.5)
    ratio = amplitudes[0] / amplitudes[1]
    assert isclose(ratio, exp(2*b*q*tau), rel_tol=1e-9)
    print("RK4    a=%g b=%.8g q=%g   amplitudes %.8g, %.8g   ratio %.8g"
          % (a, b, q, *amplitudes, ratio))


# Revision 2. Support, admission, output and renewal, tested exhaustively on a
# small set. Each operation at each point is absent or gives an output and successor.
def bridge_checks():
    states = range(3)
    opts = [None] + list(product(range(2), states))
    count = 0
    for transitions in product(opts, repeat=3):
        for r in product(range(3), repeat=3):
            def graph(i):
                raw = transitions[i]
                return frozenset() if raw is None else frozenset([(raw[0], r[raw[1]])])
            equality = factors(states, r.__getitem__, graph)
            admission = factors(states, r.__getitem__, lambda i: transitions[i] is not None)
            admitted = [i for i in states if transitions[i] is not None]
            out = factors(admitted, r.__getitem__, lambda i: transitions[i][0])
            renew = factors(admitted, r.__getitem__, lambda i: r[transitions[i][1]])
            assert equality == (admission and out and renew)
            count += 1
    assert count == 9261
    print("Bridge Partial deterministic tables and readings:", count)


def five_places():
    cat = [''.join(s) for s in product("AB", repeat=5) if s.count("A") in (3,4)]
    assert len(cat) == 15
    neighbors = {x: [y for y in cat if sum(a != b for a,b in zip(x,y)) == 1]
                 for x in cat}
    assert {sum(x != y for y in cat) for x in cat} == {14}
    degrees = {x: len(neighbors[x]) for x in cat}
    assert Counter(degrees.values()) == Counter({4:5, 2:10})
    assert all(x.count("B") != y.count("B") for x in cat for y in neighbors[x])
    actions = {x: tuple(i for i in range(5) if any(y[i] != x[i] for y in neighbors[x]))
               for x in cat}
    assert len(set(actions.values())) == 15
    assert 4 not in actions['AAAAB'] and 4 in actions['AAABA']
    for x in cat:
        paths = Counter({x:1})
        for n in range(21):
            assert sum(paths.values()) == 8**(n//2) * (degrees[x] if n%2 else 1)
            if n==2:
                assert len(paths) == (5 if degrees[x]==4 else 7)
                assert paths[x] == degrees[x]
            nxt = Counter()
            for y, count in paths.items():
                for z in neighbors[y]:
                    nxt[z] += count
            paths = nxt
    print("Five   All 15 assignments through depth 20, two-step totals 8/8, endpoints 5/7, returns 4/2.")
    print("       Stable classes for whole, single count and named flips: 1, 2, 15.")


def lc_checks():
    # Free circuit L=C=1 at quarter-cycle multiples. Exact rational charges.
    def turn(z):
        return (z[1], -z[0])
    def record(z):
        return (z[0], Fraction(z[0]**2 + z[1]**2, 2))
    points = list(product(range(-5,6), repeat=2))
    assert factors(points,record,lambda z:record(turn(turn(z))))
    assert not factors(points,record,lambda z:record(turn(z)))
    assert all(record(turn(turn(z))) == (-z[0],record(z)[1]) for z in points)
    assert all(turn(turn(turn(z)))[0] == -z[1] for z in points)
    # Numerical check of lag and delay formulas at non-unit L,C.
    for L,C in [(1,1),(2,3),(3,5)]:
        w = (L*C)**(-0.5)
        for q,cur in product((-2.,0.,3.),(0.5,1.,3.)):
            for psi in (0.1,1.2,pi/2,pi,3.8):
                qr = q*cos(psi)
                qs = [qr+s*cur*sin(psi)/w for s in (-1,1)]
                assert abs(max(abs(p-qr) for p in qs)-cur*abs(sin(psi))/w)<1e-11
                for phi in (0.1,pi/2,2.2):
                    old = q*cos(phi)-cur*sin(phi)/w
                    assert abs(w*(q*cos(phi)-old)/sin(phi)-cur)<1e-11
    print("LC     Quarter and half turns exact on 121 lattice points. Lag and delay examples passed.")


def parent():
    # Unit h1=h2=g=1 and L=diag(1,1) give the symmetric mode w=(1,1).
    # Also test unequal inductances, with positive h_i=L_i and g=1.
    for L in [(1,1),(2,3),(3,1)]:
        for port in product(range(-3,4),repeat=2):
            if port == (0,0):
                continue
            matched = (L[1]*port[0] == L[0]*port[1])
            preserved = True
            for a,z in product(range(-2,3),repeat=2):
                diff = sum(port)*a-z
                acceleration = tuple(-a - Fraction(p*diff,m) for p,m in zip(port,L))
                preserved &= acceleration[0] == acceleration[1]
            assert matched == preserved
    print("Port   Matched and unmatched couplings checked for 3 mass pairs and 48 nonzero ports each.")


def nine():
    # From Closure to Composition, eq. 28. Office 39' identified with 39 at
    # the same level. Each axis may have its own bijective coding.
    cycle = ("39","69","99","96","66","36","33","63","93")
    labels = "369"
    counts = Counter()
    for a,b in product(permutations(range(3)),repeat=2):
        ix = dict(zip(labels,a))
        jx = dict(zip(labels,b))
        values = [P[ix[x],jx[y]] for x,y in cycle]
        if a == b == (0,1,2):
            assert [values[(cycle.index(c)+1)%9] for c in ("99","66","33")] == [
                e[0],scale(-1,e[2]),e[2]]
        for k in range(9):
            closed = factors(range(9),values.__getitem__,lambda i:values[(i+k)%9])
            assert closed == (k==0)
            sizes = tuple(len({tuple(values[(i+j*k)%9] for j in range(d))
                               for i in range(9)}) for d in (1,2,3))
            counts[sizes] += 1
    assert counts == Counter({(7,7,7):36,(7,9,9):264,(7,8,9):24})
    print("Cycle  Distinct readings at lengths 1, 2, 3 for 36 codings x 9 strides:",dict(counts))


bridge_checks()
five_places()
lc_checks()
parent()
nine()
