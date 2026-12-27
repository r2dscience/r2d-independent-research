"""Optional numerical check of the four-link clock in R²D Evaluation 004.

Run with NumPy and SciPy installed:
    OPENBLAS_NUM_THREADS=1 python3 checks/clock_hamiltonian.py

The actual evolution uses the full Hamiltonian in the single-excitation
clock sector. The short formulas below supply only the comparison values.
Units are hbar = omega = 1. Site 0 is the leftmost tensor factor.
"""
from itertools import permutations
from math import comb, cos, pi, sin, sqrt

import numpy as np
from scipy.linalg import expm


K = 4
WORDS = sorted({"".join(w) for w in permutations("AABB")})
GATES = {
    "A": -1j * np.array([[0, 1], [1, 0]]),
    "B": -1j * np.array([[0, -1j], [1j, 0]]),
}
SWAP = np.eye(4)[[0, 2, 1, 3]]
E = np.eye(K + 1)
PLUS = (E[1] - 1j * E[3]) / sqrt(2)
MINUS = PLUS.conj()
TOL = 2e-12


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=TOL, rtol=0)


def hamiltonian(word, moving):
    """Clock first. Each off-diagonal block acts on the entire data space."""
    d = 2 ** (K + 1) if moving else 2
    h = -K / 2 * np.eye((K + 1) * d, dtype=complex)
    for k, letter in enumerate(word, 1):
        gate = GATES[letter]
        if moving:
            # Swap sites k-1 and k, then apply the gate at destination k.
            pair = np.kron(np.eye(2), gate) @ SWAP
            gate = np.kron(np.kron(np.eye(2 ** (k - 1)), pair), np.eye(2 ** (K - k)))
        step = sqrt(k * (K + 1 - k)) / 2 * gate
        previous = slice((k - 1) * d, k * d)
        current = slice(k * d, (k + 1) * d)
        h[current, previous] = step
        h[previous, current] = step.conj().T
    check(h, h.conj().T)
    return h


def embedding(site, moving, blank):
    """Two columns place the logical basis at one site, with all other sites blank."""
    if not moving:
        return np.eye(2)
    bits = np.eye(2)[:, [blank]]
    result = np.ones((1, 1))
    for j in range(K + 1):
        result = np.kron(result, np.eye(2) if j == site else bits)
    return result


def reduce_clock(columns):
    """Trace out data and average the two input basis states with equal weight."""
    rows = columns.reshape(K + 1, -1)
    return rows @ rows.conj().T / 2


def predicted_clock(word, t, moving, blank):
    """Check every clock entry using the two-dimensional interval products."""
    c, s = cos(t / 2), sin(t / 2)
    a = np.array([sqrt(comb(K, k)) * c ** (K - k) * (-1j * s) ** k
                  for k in range(K + 1)])
    rho = np.diag(abs(a) ** 2).astype(complex)
    for j in range(K):
        interval = np.eye(2)
        for k in range(j + 1, K + 1):
            interval = GATES[word[k - 1]] @ interval
            overlap = interval[blank, blank] if moving else np.trace(interval)
            rho[k, j] = a[k] * a[j].conjugate() * overlap / 2
            rho[j, k] = rho[k, j].conjugate()
    return rho


def outcomes(rho):
    p = np.vdot(PLUS, rho @ PLUS)
    q = np.vdot(MINUS, rho @ MINUS)
    return np.array([p, q, 1 - p - q])


def check_layout(moving, blank=0):
    h = {w: hamiltonian(w, moving) for w in WORDS}
    start = np.kron(E[:, [0]], embedding(0, moving, blank))
    end = np.kron(E[:, [K]], embedding(K, moving, blank))
    for t in (pi / 4, pi / 2, 3 * pi / 4, pi):
        clocks = {}
        for word in WORDS:
            columns = expm(-1j * t * h[word]) @ start
            rho = reduce_clock(columns)
            check(rho, predicted_clock(word, t, moving, blank))
            clocks[word] = rho
            if t == pi:
                # Include phase and all vacated sites in the arrival test.
                sign = -1 if word in ("ABAB", "BABA") else 1
                check(columns, sign * end)

        classes = []
        for rho in clocks.values():
            if all(np.max(abs(rho - other)) > TOL for other in classes):
                classes.append(rho)
        expected = 1 if t == pi else (6 if moving else 3)
        if len(classes) != expected:
            raise AssertionError((moving, blank, t, len(classes), expected))

        first, second = clocks["AABB"], clocks["BBAA"]
        # Optimal one-copy discrimination for two equally likely schedules.
        difference = first - second
        success = 0.5 + np.sum(abs(np.linalg.eigvalsh(difference))) / 4
        x = sin(t / 2) ** 2
        check(success, 0.5 + (2 * x**2 * (1 - x)**2 if moving else 0))
        if moving:
            favored, other = (second, first) if blank else (first, second)
            p, q = outcomes(favored), outcomes(other)
            # On the third outcome guess at random.
            check((p[0] + q[1]) / 2 + (p[2] + q[2]) / 4, success)
            if t == pi / 2:
                check(outcomes(favored), [3/8, 1/8, 1/2])
                check(outcomes(other), [1/8, 3/8, 1/2])
        else:
            check(first, second)


if __name__ == "__main__":
    check_layout(False)
    check_layout(True, 0)
    check_layout(True, 1)
    print("Direct Hamiltonians passed: 10 and 160 dimensions, six schedules, four times.")
    print("Interior clock classes: 3 fixed, 6 moving. All endpoint columns verified.")
    print("Halfway: 5/8 optimal success. Changing the blank reverses the favored outcome.")
