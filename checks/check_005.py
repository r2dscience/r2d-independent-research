#!/usr/bin/env python3
"""Finite checks for R²D Evaluation 005. Run with Python 3, no dependencies.

All comparisons use integers or fractions. Powers eliminate square and fourth
roots. These examples check the argument, not galaxy data or physical premises.
"""

from collections import Counter
from fractions import Fraction as F
from itertools import product

if not __debug__:
    raise SystemExit("Run without -O or -OO so that all assertions execute.")


def mean(values, weights):
    assert len(values) == len(weights) and all(w > 0 for w in weights)
    return F(sum(w * x for w, x in zip(weights, values)), sum(weights))


def cuts():
    count = 0
    for n in range(1, 7):
        for weights in product(range(1, 5), repeat=n):
            total = sum(weights)
            tails = [F(sum(weights[k:]), total) for k in range(n + 1)]
            assert all(tails[k] - tails[k + 1] == F(w, total)
                       for k, w in enumerate(weights))
            linear = all(t == 1 - F(k, n) for k, t in enumerate(tails))
            assert linear == (len(set(weights)) == 1)
            count += 1

        for k in range(1, n + 1):
            unit, c = F(7, 13), 299_792_458
            radius, d = n * unit, k * unit
            q, a = c**2 / radius, c**2 / d
            mu = 1 - q / a
            assert mu == 1 - d / radius == F(n - k, n)
            # A common multiplier on both widths cancels before evaluation.
            assert (1 / d - 1 / radius) / (1 / d) == mu
            assert (mu == 0) == (k == n)
    assert 1 - F(1, 2) == F(1, 2) and 1 - F(1, 2)**2 == F(3, 4)
    places = list(product(range(4), repeat=2))
    assert sum(i >= 2 for i, j in places) == 8
    assert sum(i >= 2 or j >= 2 for i, j in places) == 12
    print(f"005.1  {count:,} multiplicity lists, all cuts, and horizon ratios passed.")


def records():
    catalogs = projections = 0
    for n in range(1, 4):
        cube = list(product((0, 1), repeat=n))
        for mask in range(1, 1 << len(cube)):
            omega = {x for i, x in enumerate(cube) if mask & (1 << i)}
            catalogs += 1
            for k in range(n + 1):
                counts = Counter(x[:k] for x in omega)
                cap = 2**(n - k)
                assert sum(counts.values()) == len(omega)
                assert all(1 <= w <= cap for w in counts.values())
                full = {y + z for y in counts for z in product((0, 1), repeat=n - k)}
                assert (min(counts.values()) == cap) == (omega == full)
                projections += 1

    for n in (3, 8):
        cube = list(product((0, 1), repeat=n))
        even = [x for x in cube if sum(x) % 2 == 0]
        for i in range(n):
            def visible(x):
                return x[:i] + x[i + 1:]

            free = Counter(map(visible, cube))
            locked = Counter(map(visible, even))
            assert free.keys() == locked.keys() and len(free) == 2**(n - 1)
            for y in free:
                assert (free[y], locked[y]) == (2, 1)
                assert F(free[y], len(cube)) == F(locked[y], len(even)) == F(1, 2**(n - 1))
            untouched = list(cube)
            reset = [x[:i] + (0,) + x[i + 1:] for x in cube]
            for after, recovery in ((untouched, 1), (reset, F(1, 2))):
                assert all(visible(x) == visible(z) for x, z in zip(cube, after))
                assert F(sum(x == z for x, z in zip(cube, after)), len(cube)) == recovery
        if n == 3:
            assert [x[-1] for x in even if x[:2] == (1, 0)] == [1]
    print(f"005.2  {catalogs} nonempty catalogs, {projections:,} projections, "
          "parity and reset checks passed.")


def response(g, q, u):
    return 1 - F(q, g + u)


def check_residuals(g, b, q, residuals, weights):
    horizons = [g + u for u in residuals]
    assert all(a >= q > 0 for a in horizons)
    mu = mean([response(g, q, u) for u in residuals], weights)
    harmonic = 1 / mean([F(1, a) for a in horizons], weights)
    target = g + b + q
    assert (g * mu == b) == (harmonic == target)
    if g * mu == b:
        gap = mean(residuals, weights) - (b + q)
        loss = mean([F((u - b - q)**2, g + u) for u in residuals], weights)
        assert gap == loss >= 0
        assert (gap == 0) == (len(set(residuals)) == 1)
    return mu, harmonic


def check_orbits(g, b, q, values, weights):
    assert min(values) >= 0
    assert mean(values, weights) == g
    assert mean([F(x**2, x + q) for x in values], weights) == b
    m = max(values)
    ratios = [F(x, x + q) for x in values]
    assert all(t >= F(x, m + q) for x, t in zip(values, ratios))
    assert mean(ratios, weights) == F(b, g + b) >= F(g, m + q)
    assert m >= g + b
    assert (m == g + b) == (set(values) == {0, m})


def examples():
    b, q = 9, 40
    assert 24**2 == b * (24 + q) and 21**2 == b * (b + q)
    assert 24 * response(24, q, q) == b
    assert response(21, q, q) == F(21, 61) != F(b, 21)
    assert response(21, q, 49) == F(3, 7) == F(b, 21)
    assert check_residuals(21, b, q, [42, 63], [3, 2]) == (F(3, 7), 70)
    assert mean([42, 63], [3, 2]) == F("50.4")
    # Preserve the count as well as its effective value when adding new records.
    def pool(residuals, weights):
        return mean([21 * response(21, 40, u) for u in residuals], weights)
    assert pool([42, 63, 63], [3, 2, 1]) == F(28, 3)
    assert pool([49, 63], [1, 1]) == 10
    for extra, weight in product(range(19, 100), range(1, 11)):
        assert pool([42, 63, extra], [3, 2, weight]) == pool([49, extra], [5, weight])
    check_orbits(21, b, q, [0, 30], [3, 7])
    print("§§5–7  g = 24 versus 21. Five residuals give H = 70 and mean u = 50.4.")
    print("       One additional record gives 28/3 versus 10. Preserving weight five passes 810 extensions.")
    print("       Ten orbital records give mean X = 21, mean of X²/(X + q) = 9, max X = 30.")


def orbit_sweep():
    # Choose rational g > b, then solve the published curve for q.
    # Each pair also defines a distinct q1 for the unmodified balance.
    count = 0
    for b, delta in product(range(1, 33), repeat=2):
        g = b + delta
        q1, q = F(g**2, b) - g, F(g**2, b) - b
        assert g**2 == b * (g + q1) == b * (b + q)
        assert q - q1 == g - b > 0
        assert g * response(g, q1, q1) == b
        assert g * response(g, q, q) != b
        # On and off the curve, invert the force balance without imposing u.
        for scale in (q1, q, q + b):
            u = F(scale * g, g - b) - g
            assert g * response(g, scale, u) == b
            assert (u == b + scale) == (g**2 == b * (b + scale))
        for u in (q, b + q, b + q + 1):
            assert (g * response(g, q, u) == b) == (u == b + q)

        # Fixed orbit. Weights proportional to A on either side of H give
        # harmonic mean H, while equal weights give a different response.
        h = g + b + q
        residuals = [q, q + 2 * b]
        for us, weights, match in (([q], [1], False), ([q + b], [1], True),
                                   (residuals, [h - b, h + b], True),
                                   (residuals, [1, 1], False)):
            mu, _ = check_residuals(g, b, q, us, weights)
            assert (mu == F(b, g)) == match

        # Fluctuating orbit. Check equality and a strict three-point example.
        m = g + b
        check_orbits(g, b, q, [0, m], [b, g])
        upper = 2 * m
        low_rate, high_rate = F(g, g + q), F(upper, upper + q)
        p = (high_rate - F(b, g)) / (high_rate - low_rate)
        r = (1 - p) * F(g, upper)
        check_orbits(g, b, q, [0, g, upper], [1 - p - r, p, r])

        # A single spherical orbit fixes all three ratios, including rho².
        radius, g0 = 3, 5
        mb, mdyn = F(b * radius**2, g0), F(g * radius**2, g0)
        gn = F(g * radius**2, mb)
        mu = response(g, q, b + q)
        rho2 = F(g0, gn)
        assert F(g, b) == mdyn / mb == 1 / mu == gn / g0
        assert gn * rho2 == g0 and rho2 == mu and rho2**2 == 1 / (1 + q / b)
        count += 1
    print(f"005.3–5  {count:,} parameter pairs passed the balance, averaging, "
          "sharp bound and calibration checks.")


def maximum_and_rings():
    # y = g1 / b. Work with v1^4 / v2^4 = g1^2 / g2^2.
    ys = {1 + F(i, j) for i, j in product(range(1, 65), repeat=2)}
    winners = set()
    for y in ys:
        b = 1
        q = b * y * (y - 1)
        g1, g2_sq = b * y, b * (b + q)
        assert g1**2 == b * (g1 + q)
        ratio4 = g1**2 / g2_sq
        assert 1 / ratio4 == F(3, 4) + (1 / y - F(1, 2))**2
        assert 1 < ratio4 <= F(4, 3)
        assert (ratio4 == F(4, 3)) == (2 * b == q)
        if ratio4 == F(4, 3):
            assert g1 == q and g2_sq == 3 * q**2 / 4
            winners.add(y)
    assert winners == {2}
    assert F("1.07455")**4 < F(4, 3) < F("1.07465")**4
    peak_b = F(299_792_458**2, 88 * 10**25)
    assert F("1.015e-10") < peak_b < F("1.025e-10")

    # Fixed G0 Mb = q in units with first radius 1.
    q = 40
    bs = [F(q, r**2) for r in range(1, 33)]
    d2 = [1 + q / b for b in bs]
    assert bs[:2] == [q, F(q, 4)] and d2[:2] == [2, 5]
    assert all(left < right for left, right in zip(d2, d2[1:]))
    print(f"005.6  {len(ys):,} rational y values. Peak speed excess 7.46% "
          "at b = q/2 (about 1.02e-10 m/s²).")
    print("§9     The first two rings require D² = 2 and 5. All 32 calibrations differ.")


if __name__ == "__main__":
    cuts()
    records()
    examples()
    orbit_sweep()
    maximum_and_rings()
