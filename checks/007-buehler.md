# Evaluation 007 · Source record and reproducible checks

**Josh E. Baker · Published December 28, 2026**

[The Harmony Selects the Notes](../evaluations/007-buehler.md) · [Print edition](../print/R2D-Evaluation-007-Buehler.pdf) · [Lean proofs](007-buehler/Harmony.lean) · [Verification report](007-buehler/audit.txt)

Download [Which note fits?](007-buehler/Which-Note-Fits.html) using GitHub’s **Download raw file** button and open the saved HTML in a browser. It works offline and is silent.

The example starts with XXYY. Replace any one voice with Z. The other three voices have stayed exactly the same, but the quartet now realizes the specified harmony. To see the converse, keep the fourth singer on X and compare XXYX with XZYX. The permission to sing X changes when the second voice changes.

## Which claims were checked?

| Argument | Independent verification |
| --- | --- |
| Interchangeability and the test for an adequate reading | Lean proves both directions for arbitrary relations. |
| Proposition 007.1 | Lean and Python enumerate all 81 assignments. The exhibit test independently checks each displayed choice. |
| Proposition 007.2 | Lean proves the pair bound for every list of 51 other class sizes adding to 1,819. Python checks the minimum, including the class of 181, and the analogous bound for structural models. |
| Proposition 007.3 | Python enumerates all 160,000 dial settings in each of two abstract dictionaries and checks the marginal counts and allowed completions. |
| Proposition 007.4 | Lean proves the overlap bounds from the stated counts. Python constructs a finite witness attaining all three lower bounds together. |
| Crossed comparison | Lean proves the identities for integer totals, equivalent to fractions after division by a common positive denominator. Python checks 14,641 combinations of four totals. |

The study's figures enter as reported premises. The examples and proofs here are independent of the author's code. The exhibit models one simultaneous requirement, with no register or voice-leading restrictions. The two dictionaries test what is inferable from class sizes alone. Neither reproduces a musical composition or a molecular sequence.

## Reproduce the checks

Use Lean 4.19.0 with its standard library, Python 3.10 or later and Node.js 18 or later. Run from the repository root.

```sh
sh checks/007-buehler/check.sh
node checks/007-buehler/test-exhibit.cjs
```

The first command builds [Harmony.lean](007-buehler/Harmony.lean) in a temporary directory, runs [Audit.lean](007-buehler/Audit.lean) and then [verify.py](007-buehler/verify.py). It uses the toolchain pinned in [lean-toolchain](007-buehler/lean-toolchain). The audit covers 12 named theorems and additional compiler-generated declarations. It rejects dependencies outside the three standard axioms listed in the report. The second command exercises the embedded JavaScript in a small in-memory document model. It checks choices and displayed results, without testing browser layout.

Saved outputs are [the Lean audit and numerical checks](007-buehler/audit.txt), [the Python results](007-buehler/results.txt) and [the exhibit tests](007-buehler/exhibit.txt). On systems with GNU coreutils, run `sha256sum -c checks/007-buehler/SHA256SUMS` before rebuilding to verify the supplied files.

## Primary sources and scope

- Markus J. Buehler, [A Formally Verified Encoding of Protein Sequence and Structure Into Tonal Music](https://www.alphaxiv.org/abs/2612.protein-sequence-structure-tonal-music). The [paper](https://www.alphaxiv.org/pdf/2612.protein-sequence-structure-tonal-music) describes the structure-based encoding on pp. 3–5. Pages 18–19 distinguish structural models, written leads, count triples and selected chorale settings. Page 21 reports the separate long-string database comparison. Page 25 reports the paired outcomes, scale changes and chord retention.
- [The author’s listening guide](https://github.com/lamm-mit/Protein-Music-Listening/blob/7332dd317cbb10dab6e51f2bd7e53392d7865681/README.md#L7-L21) supplies the example of different settings under the same harmonic constraints.
- The [evaluation series](https://github.com/r2dscience/r2d-independent-research/blob/main/README.md) supplies the editorial method. The article links directly to R²D Addenda 010, 186, 217 and 233 at a fixed canon revision.

The crossed comparison on page 7 is a proposal. To evaluate it on the existing scores, specify a common alignment, eligible positions and weights before examining gains. Report any omitted positions. For each run, calculate all four fractions on that common basis and check whether the matched starting and ending fractions reproduce the reported direction. If they differ, distinguish the matched subset from the original 70 runs. The published medians cannot supply the missing comparisons. No molecular calculations or author-supplied formal proofs were rerun.

## Rebuild the PDF

The following commands also run from the repository root.

The supplied figures include both PNG and vector PDF versions. With Pandoc, XeLaTeX, PyMuPDF, IBM Plex Sans, Nimbus Roman and Latin Modern Math installed, run `python3 checks/007-buehler/typeset/build.py`. The template uses the Linux URW font directory in [preamble.tex](007-buehler/typeset/preamble.tex). Adjust the font path for another system. To recreate the figure assets, install ReportLab, set the IBM Plex Sans path in [figures.py](007-buehler/typeset/figures.py) and run `python3 checks/007-buehler/typeset/figures.py` before the build.

Copyright © 2026 Josh E. Baker. All rights reserved. Third-party materials remain subject to their respective terms.
