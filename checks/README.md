# Reproducible checks

Run the commands from the repository root with assertions enabled. Use Python 3.9 or later for Evaluations 001–006. For 007 use Python 3.10 or later, Lean 4.19.0 and Node.js 18 or later. The finite checks use only the standard library. The optional Hamiltonian calculation for Evaluation 004 also uses NumPy and SciPy. Regenerating the illustrations for Evaluations 005 and 006 uses NumPy and Matplotlib. The spectral comparison for 006 uses NumPy and the supplied zero ordinates.

| Reading | What the script checks | Run |
| --- | --- | --- |
| [Series introduction](../README.md) | One bit about the valve request, kit choice and the six pairs | `python3 checks/check_introduction.py` |
| [001 · Schiller](../evaluations/001-schiller.md) | Rotation classes, extensions, joint counts and π bounds | `python3 checks/check_001.py` |
| [002 · Marr](../evaluations/002-marr.md) | Continuation, five places, circuit modes and nine roles | `python3 checks/check_002.py` |
| [003 · Nielsen](../evaluations/003-nielsen.md) | Hopf projections, winding counts, joint phase measurements and event order | `python3 checks/check_003.py` |
| [004 · Hutchison](../evaluations/004-hutchison.md) | Clock readings, instruction order, finite baths and orbital recoil | `python3 checks/check_004.py` |
| [004 · Direct clock simulation](004-hutchison.md) | Full Hamiltonian evolution and the proposed five-in-eight test | `python3 checks/clock_hamiltonian.py` |
| [005 · McCulloch](../evaluations/005-mcculloch.md) | Horizon counts, hidden choices, galaxy rotation, averaging and the two-orbit test | `python3 checks/check_005.py` |
| [006 · OpenAI](../evaluations/006-openai.md) | Joint counts, prime steps, signed cancellation, marked returns and finite resolution | `python3 checks/check_006.py` |
| [006 · Spectral comparison](006-openai.md) | Five predicted contributions compared with a sum over 320 positive zeta zeros | `python3 checks/spectral_006.py` |
| [007 · Buehler](../evaluations/007-buehler.md) | [Lean proofs](007-buehler/Harmony.lean), axiom audit, quartets, pair and overlap bounds, two dictionaries and crossed comparisons | `sh checks/007-buehler/check.sh` |
| [007 · Four voices](007-buehler.md) | All 81 assignments and the choices displayed by the interactive example | `node checks/007-buehler/test-exhibit.cjs` |

[Evaluation 002](002-marr.md), [Evaluation 003](003-nielsen.md), [Evaluation 004](004-hutchison.md), [Evaluation 005](005-mcculloch.md), [Evaluation 006](006-openai.md) and [Evaluation 007](007-buehler.md) include separate notes on the derivations and the scope of the checks.

## Series introduction

The [repair example](check_introduction.py) assigns equal weight to all four requests. Each message identifies a pair of requests. Knowing the line lets the crew choose the right kit every time. Knowing the valve number alone leaves its best success rate at one half. With a universal kit, either message still gives one bit about the request, and the choice of kit requires none.

## Checks for Evaluation 001

The [evaluation](../evaluations/001-schiller.md) refers to the December 25, 2026 manuscript supplied as `tinytheory23.pdf` (41 pages). The author's [project page](https://www.motionmountain.net/quantumgravity.html) provides broader context. The author's manuscript is not redistributed here.

## From binary assignments to marked records

Theorem 001.1 equates two ratios. One can also match the underlying objects after retaining their common multiplicity.

Append a plus sign to each word of length $2m$ with $m$ plus signs. Append a minus sign to each word of length $2m$ with $m+1$ plus signs. Together these give every word of length $2m+1$ with $m+1$ plus signs and $m$ minus signs exactly once.

Group the longer words by cyclic rotation. A repeated block would repeat a number of times dividing both $m$ and $m+1$, so every class has exactly $2m+1$ distinct rotations. Within each class, $m+1$ rotations end in plus and $m$ in minus. This realizes the two native counts with a common class count $C_m$,

$$
W_m(0)=(m+1)C_m,\qquad W_m(1)=mC_m,\qquad
C_m=\frac{\binom{2m}{m}}{m+1}.
$$

For each class, number its minus endings from one to $m$. Give the plus endings the same labels and one star. Fix an ordering once, for instance lexicographic order within each set. Across $m$ independently admitted places the same tuple of rotation classes can accompany both readings. Preserve that tuple while applying the star correspondence of §3. It gives one marked record per central assignment tuple, and one ordinary record per adjacent assignment tuple. Both counts retain the common factor $C_m^m$.

This is a reversible construction. The numbering and interpretation as cuts are specified here. A strand geometry would supply its own physical classification.

## Scope of the tests

- For $m=1,\ldots,6$, enumerate binary rotation classes, increasing cuts and starred words. Verify the inverse correspondence and every finite coefficient, as well as the exact ratio.
- Enumerate all rank orders through eight ranks. Verify the conditional factor only under equal weights and one prescribed successful order.
- For two and three labels, enumerate the six-place examples of Proposition 001.2 and check each possible omission. At 720 labels, use the exact completion counts in the proof. Exhaustive enumeration at 720 is unnecessary.
- Check the four-place count in the series introduction, the recurrence for its bounds on $\pi$, and the numerical factor in the mass example.

These are finite arithmetic checks. The proofs of the general identities are in the text. The checks do not establish a physical horizon measure, a strand transition rate or a particle mass.
