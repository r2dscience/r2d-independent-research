# Reproducing Evaluation 004

**Can a clock remember the calculation?**  
Josh E. Baker · December 27, 2026

[Read the evaluation](../evaluations/004-hutchison.md) · [Illustrated PDF](../print/R2D-Evaluation-004-Hutchison.pdf) · [Recorded output](004-results.txt)

## How to run the checks

Run these commands from the repository root with Python assertions enabled.

```sh
python3 checks/check_004.py
python3 checks/clock_hamiltonian.py
```

The [finite enumeration](check_004.py) uses only the Python standard library, version 3.9 or later. The independent [Hamiltonian calculation](clock_hamiltonian.py) uses NumPy and SciPy. The recorded run used NumPy 2.3.5 and SciPy 1.17.0 with one OpenBLAS thread. No network connection is required once these packages are available.

## The most direct comparison

Use the word in chronological order. AABB means that A acts first and the last operation is B. Both AABB and BBAA return the original logical state. For the moving implementation the logical state ends at the last data site. The initial spin is maximally mixed.

The clock starts at position 0. At half transfer, the probabilities of finding it at positions 0 through 4 are always $1/16,4/16,6/16,4/16,1/16$. Compare the two clock sites 1 and 3 in the coherent basis specified in §7. Include every trial.

| Spin and preparation | Word | First output | Second output | Other | Best one-trial decision for the pair |
|---|---|---:|---:|---:|---:|
| Fixed | Either | 1/4 | 1/4 | 1/2 | 1/2 |
| Moving, zero blanks | AABB | 3/8 | 1/8 | 1/2 | 5/8 |
| Moving, zero blanks | BBAA | 1/8 | 3/8 | 1/2 | 5/8 |
| Moving, one blanks | AABB | 1/8 | 3/8 | 1/2 | 5/8 |
| Moving, one blanks | BBAA | 3/8 | 1/8 | 1/2 | 5/8 |

The decision assumes equal prior weights, a known blank preparation and calibrated gate and analyzer phases. If the analyzer labels are reversed, the first and second columns exchange. If the experimenter forgets which of the two uniform blank preparations was used, an equal mixture removes this advantage. The remaining site outcomes occur on half the trials. Guessing on those gives another $1/4$ of all trials correct, for $3/8+1/4=5/8$.

The clock matrices are states of the actual clock subsystem in the same laboratory basis. The step-dependent change of coordinates in §3 acts jointly on data and clock. Tracing out data after that change, while leaving the observables untransformed, would answer a different question. A fixed physical phase standard for the clock is part of the experiment.

## What the programs check

### Exact finite enumeration

1. For all 2,046 nonempty binary words through length ten, the script multiplies every contiguous interval of A and B and forms the complete overlap records with the common clock coefficients removed. The fixed clock merges precisely the globally exchanged labels. The moving clock merges only the two constant words. The gates have entries in $`\{0,1,-1,i,-i\}`$ and each product stays in that set entry by entry. These small Gaussian integers are exactly representable.
2. Among the 17,576 balanced words of lengths 2 through 16, it checks the product relative to the reference order, inversion parity and sign-class sizes. It computes both the connected components of the two-sign incidence relation and the number of distinct joint reports. The odd reference is $BA$, unlike the even reference $I$.
3. It checks squared signal bounds using integer binomial weights through 64 steps. The two-program time and blank-mixture examples use rational arithmetic.
4. It compares the finite-bath formula with explicit sorting for six spectra and class sizes 1 through 12. It then enumerates 163,466 permutations over nine register partitions, retaining exact probabilities and normalized energy costs for four initial bath populations. Every permutation obeys the proposed bound, and permutations attain the endpoints of its line segments. The proof in §10 extends the bound to all unitaries and uses two-state rotations to interpolate between endpoints.
5. It checks 41 controlled impulse choices in §11. Angular momenta use the two impulse sites at positions $+1/2$ and $-1/2$. The two initially stationary receivers take opposite local impulses. Total linear and angular momentum and total energy including the stored internal part are conserved in this ledger.

### Direct Hamiltonian calculation

The second program does not use the first program. It constructs the operator in the one-excitation clock sector from the specified forward gates, their adjoints, the couplings and the constant energy shift. It exponentiates the resulting 10 by 10 and 160 by 160 matrices in units $\hbar=\omega=1$. It first evolves each logical basis input, then averages their probabilities and traces out the data.

The 72 comparisons cover six words, four times and three preparations. The numerical check uses an absolute tolerance of $2\times10^{-12}$ and zero relative tolerance. It tests every reduced matrix entry, endpoint states including phases, the number of distinct clock states, the proposed detector probabilities and the optimal binary discrimination probability from the eigenvalues of the clock-state difference.

## Scope

The six-word apparatus combines the step Hamiltonian and quaternionic orders of Hutchison’s [Paper VI](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex). The fixed-spin layout reuses a shared qubit. The transport layout applies a two-qubit exchange followed by the gate on the destination. These are two chosen realizations of the comparison. Neither calculation certifies the complete compiler or the exceptional-algebra claims in the paper.

The bath exercise starts with a register already containing the orthogonal word labels. Estimating the program from a single unknown clock and rewriting a supplied label register are different tasks. The impulse exercise uses controlled interactions of finite duration idealized as kicks. It supplies no orbit reconstruction theorem for Newtonian scattering. All results here are mathematical or numerical. No laboratory outcomes are reported.
