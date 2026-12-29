# Evaluation 006 · Source record and reproducible checks

**Josh E. Baker · Published December 28, 2026**

[Evaluation 006](../evaluations/006-openai.md) · [Print edition](../print/R2D-Evaluation-006-OpenAI.pdf) · [R²D canon history](../history/README.md) · [Titles and dates](../history/Canon-texts.csv) · [Commit history](../history/Canon-commits.csv)

The question is whether a comparison defined using arithmetic cohomology can distinguish two ways of refining the same count. The answer uses three pieces of mathematics. The cyclic classification determines the refinements, the displacement formula gives their measured weights, and the comparison of labels tells us which marks survive. The global BSD argument requires more than these identities.

## The R²D canon record

The [original edition note](https://github.com/r2dscience/r2d-canon-publication/blob/17064b4f76b66fe071e57e1c5eee00b9caa9525d/index.qmd) records September 14 as the archival baseline. [The authority statement](https://github.com/r2dscience/r2d-canon-publication/blob/17064b4f76b66fe071e57e1c5eee00b9caa9525d/README.md) distinguishes the scientific revision of September 25 from the transfer of authority to the editable Markdown Parts I–IV on October 7. The [current edition note](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/index.qmd), [chapter list](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/_quarto.yml) and [authority rule](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/README.md) identify the sources used here. The canon is by Josh E. Baker and Julie A. Ellsworth. Josh E. Baker is the author of the Lean companion.

The complete register includes 209 listed paths, including 202 addenda, through commit dfef32f. It treats first listing, manuscript date, formal review and later changes as separate events. October uses daylight time. The following table gives the December commits most relevant to this argument. Times are from the repositories. They establish no independent date for a website deployment.

| December 2026 event | Pacific (PST) | UTC |
|---|---|---|
| [173 · First listing](https://github.com/r2dscience/r2d-canon-publication/commit/68b7e29fad43606d4a1d4062a2d6a7e637ca0363) | 14 16:49:02 | 15 00:49:02 |
| [176 · First listing](https://github.com/r2dscience/r2d-canon-publication/commit/3b180052933290d2cde6974b707b1733358f9494) | 17 18:53:40 | 18 02:53:40 |
| [Revision of 170–177](https://github.com/r2dscience/r2d-canon-publication/commit/a985f8878564c86e8160c541f5bbbe050d8eded7) | 19 03:03:22 | 19 11:03:22 |
| [183 · Spectral value](https://github.com/r2dscience/r2d-canon-publication/commit/00a5d4e830dc37843c54e54f4a0f6042968e45aa) | 22 09:04:08 | 22 17:04:08 |
| [185 · Finite resolving power](https://github.com/r2dscience/r2d-canon-publication/commit/118ac47473a68f15a601425143bc9e12744a8823) | 22 13:22:09 | 22 21:22:09 |
| [186 · Continuation](https://github.com/r2dscience/r2d-canon-publication/commit/6a874445ebd17496c005a0b792bb7b5ec8691a95) | 22 15:19:16 | 22 23:19:16 |
| [187 · First listing](https://github.com/r2dscience/r2d-canon-publication/commit/0bdd4d4ff3ae8d0e880a8ca4313214e2af97189b) | 22 17:49:20 | 23 01:49:20 |
| [187 · Coastline](https://github.com/r2dscience/r2d-canon-publication/commit/6ac67bbb3d4ef58cdf5fb2fe798c66693a36b3e3) and [unit](https://github.com/r2dscience/r2d-canon-publication/commit/60f599188be56ec90143aeb71dbc19ea8a761b2d) revisions | 22 18:29:29 and 19:17:47 | 23 02:29:29 and 03:17:47 |
| [188 · Identification](https://github.com/r2dscience/r2d-canon-publication/commit/d3078e5906707b2bb10b4a0d6af3ad7ef8b71dab) | 22 20:15:57 | 23 04:15:57 |
| [189 · Shared digits and length](https://github.com/r2dscience/r2d-canon-publication/commit/4bdb0b7178979da668046a3e97c8db4196429492) | 23 05:33:20 | 23 13:33:20 |
| [203 · Lean repository](https://github.com/r2dscience/r2d-lean/commit/e45f4a8569352da3dd0da1a4b65b87e53bb7b656) | 24 13:50:19 | 24 21:50:19 |
| [203 · Canon repository](https://github.com/r2dscience/r2d-canon-publication/commit/1aad16e3eeff70f75a90b52d1ad4b57d0ad0155a) | 24 13:50:43 | 24 21:50:43 |
| [205 · Signed cancellation](https://github.com/r2dscience/r2d-canon-publication/commit/92e90582f8bada5e8f1bafa8837f517f22fb49b1) | 24 15:21:43 | 24 23:21:43 |
| [204 · Revised text and reference corrections to 205](https://github.com/r2dscience/r2d-canon-publication/commit/fd47610a9cfb1a26987623295425841fa3b174db) | 25 10:01:44 | 25 18:01:44 |
| [217 · Agreement](https://github.com/r2dscience/r2d-canon-publication/commit/1d556bf1090229d5492b0bef31074975de822e5b) | 27 09:37:36 | 27 17:37:36 |
| [220–226 · Includes 225 on counting returns](https://github.com/r2dscience/r2d-canon-publication/commit/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d) | 28 06:12:39 | 28 14:12:39 |

The [original text of 203](https://github.com/r2dscience/r2d-canon-publication/blob/1aad16e3eeff70f75a90b52d1ad4b57d0ad0155a/addenda/addendum-203-primes-before-arithmetic-entropy.md#L87-L185) establishes the prime-index, shared-count and growth theorems. The [current source](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-203-primes-before-arithmetic-entropy.md) preserves that text. The [signed pairing in 205](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-205-recursive-replacement-before-arithmetic-cancellation.md#L37-L67) is used separately. The isolated-window evaluation, its numerical comparison, and the weighted resolution argument are reported in Evaluation 006 on December 28. Classical identities such as the generalized Chinese remainder theorem, the logarithmic derivative of the Euler product, Möbius cancellation and the logarithmic least-common-multiple identity have a history independent of the R²D interpretation.

## Mathematical sources and dates

[Christopher Deninger’s 1998 ICM contribution, §4, p. 181](https://ems.press/content/book-chapter-files/27103?nt=1), gives the dynamical correspondence with prime orbits of logarithmic period. See also [his 2023 paper](https://arxiv.org/abs/2301.11643v1). The word “time” describes a coordinate in the representation. The calculation supplies no identification with physical clock time.

| OpenAI source | Pacific (PST) | UTC |
|---|---|---|
| [December 19 collection](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-19-2026), [merge](https://github.com/openai/math/commit/25d68c071b4859f800ddbe07a3d51f37830104d2) | Dec 19 17:19:35 | Dec 20 01:19:35 |
| [December 25 collection](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-25-2026), [file commit](https://github.com/openai/math/commit/5fb5af031f96140e0879663415a68e2969072960) | Dec 26 22:53:23 | Dec 27 06:53:23 |
| [Pull request 11](https://github.com/openai/math/pull/11), [merge](https://github.com/openai/math/commit/0364b3e06d1c3b91010358658966a9ae79491f15) | Dec 26 23:10:00 | Dec 27 07:10:00 |

The [earlier paper on elliptic curves and symmetric powers](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L495-L515) already uses triangular windows around prime-power delays. Its weights include curve data. The December 19 collection treats rank for elliptic curves over the rationals. The claim covering the leading coefficient for all abelian varieties over number fields belongs to the December 25 collection.

The following links pin the manuscript sources in that collection. These are [research preprints](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/README.md). This evaluation checks a specified correspondence and treats the cited results as inputs. It does not certify the general proof.

- [Synthetic arithmetic cohomology I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex) gives the [two-axis length](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L477-L515), the [measure and mixed energy](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2152-L2199), [contact between labels](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2508-L2555), the [four-label example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2772-L2805) and the [coordinate criterion](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2807-L2824). The paper [works with projected intersection data](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L125-L135). No assertion about the physical existence of points follows.
- [Paper II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex) gives the [finite label construction](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L225-L265), the [product formula](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3180-L3200) and the [shift example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L590-L604). See also the [finite stages](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L5235-L5274). Its normalized coefficient length and its counting length have distinct definitions. Equality of their numerical values supplies no equivalence of objects.
- [Paper III](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-III-Periods-heights-and-regulators-December-25-2026/build/main.tex) supplies the period, height and regulator comparisons. [Paper IV](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex) treats [the local return](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L517-L542), [the effect of omitting an Euler factor](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L164-L205) and [the arithmetic inverse](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L1789-L1835). The [concluding paper](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L193-L212) treats the sign of the leading coefficient.

## How to run the checks

From the repository root, use Python 3.9 or newer. The first program uses only the standard library. The second needs NumPy. The optional figure generator needs Matplotlib and NumPy. IBM Plex Sans is used when available. The recorded environment used Python 3.12, NumPy 2.3.5, Matplotlib 3.10.8 and mpmath 1.3.0.

~~~sh
python3 -I checks/check_006.py
OPENBLAS_NUM_THREADS=1 python3 -I checks/spectral_006.py
OPENBLAS_NUM_THREADS=1 python3 -B checks/figures_006.py
~~~

[Exact checks](check_006.py) · [Exact results](006-results.txt) · [Spectral comparison](spectral_006.py) · [Numerical results](006-spectral-results.txt) · [Positive ordinates](006-ordinates.txt) · [Figures](figures_006.py)

The bounded checks enumerate the 1,128 pairs with $1\le a<b\le48$. They compare pairs reached by a common mark with pairs allowed by the difference map. They test the order of every comparable interval against the jump of the joint period and check the signed sum of §5 independently. They also check the cap, projection-compatible binary readings, their doubling images, the layer sum below and 442 weighted resolution comparisons.

The numerical script reads 320 positive ordinates generated using the imaginary part of mpmath’s zetazero function at working precision 24 decimal digits. To regenerate them in memory, install mpmath and use the optional command below.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -I checks/spectral_006.py --fresh
~~~

### Where the numerical constants enter

For ratios $3/2,2,3,4,6$ the nearest unwanted integer in logarithmic distance across all five comparisons is 7 at ratio 6. The gap $\ln(7/6)>0.15$ accommodates the shared support width. On the real side, for $u>0$ the two densities at the trivial label sum to

$$
\frac{1}{2(1-e^{-u})}+\frac{1}{2(1+e^{-u})}
=\frac{1}{1-e^{-2u}}.
$$

For $t=\ln a+x$ and $t+u=\ln b+y$, put $u=\ln(b/a)+y-x$. The real integral becomes

```math
a\iint\frac{e^x w(x)w(y)}{1-e^{-2(\ln(b/a)+y-x)}}\,dx\,dy.
```

The program uses Gauss–Legendre quadrature on both support intervals. The cosine sum in §5 uses the critical-line specialization of Paper I and pairs conjugate zeros. The program computes the spectral values before comparing with the predicted targets. Rounding can give a small negative residual at zero. The largest discrepancy with 320 positive ordinates was $2.42\times10^{-10}$ in this run. The difference between quadrature orders 192 and 256 was at most $5.60\times10^{-14}$ at the precision shown. Floating-point results may vary. Changing quadrature order checks discretization. It cannot bound the omitted tail or independently establish the Riemann hypothesis.

## What the marked comparison retains at a ramified place

Fix one place $w$ above $p$ before averaging over places. Let $P=\ln p$, let $I$ be its inertia group of order $e$, and let $\phi$ represent arithmetic Frobenius modulo $I$. The [definition of the displacement measure](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2152-L2177) puts mass $P$ uniformly on $I\phi^j$ at time $jP$ for $j\ge1$. At $-jP$ it puts $p^{-j}P$ on the inverse coset.

At time zero only nonidentity marks $h$ are tested. Write $I^r$ for upper ramification groups and $I_k$ for lower ramification groups. Then

```math
\gamma_w(\{(0,h)\})
= P\int_{-1}^\infty\frac{\mathbf1_{\{h\in I^r\}}}{|I^r|}\,dr
=\frac{P}{e}\sum_{k\ge0}\mathbf1_{\{h\in I_k\}}.
```

The interval from $-1$ to zero contributes $1/e$ for $h\in I$. Each later lower index contributes an upper interval of width $|I_k|/e$ with uniform mass $1/|I_k|$ when the mark survives. For $h\ne1$ only finitely many terms remain. This is [Paper I’s inertia example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L19764-L19784). From [its contact formula](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2508-L2555), at a common time $t$ and for two distinct marks on this orbit,

```math
M((t,g),(t,gh))=\frac{e^tP}{e}\sum_{k\ge0}\mathbf1_{\{h\in I_k\}} .
```

**What can be recovered?** Given the full single-place table with the group labels and multiplication retained, the first positive support $S=I\phi$ gives $I=SS^{-1}$. Because the lower groups are nested, the equal-time masses recover each one by

```math
I_k=\{1\}\cup\left\{h\ne1:\frac{e}{P}\gamma_w(\{(0,h)\})\ge k+1\right\}.
```

Conversely, the coset and filtration give all these masses. The coset specifies a Frobenius class modulo inertia. This calculation singles out no preferred lift. Forgetting the labels at the rational level sends the equal-time contribution to the excluded identity. The inversion applies to an individual marked place, with its weights known, before the average over places.

## Scope of the finite comparison

The order argument uses the full family of stable cyclic quotients. For example, if only 4 and 24 are admitted, the interval appears elementary even though six distinct finer answers lie over each coarser one. The analytic displacement measure still has no atom at $\ln6$. This is a direct test of the assumption about permitted classifications.

The condition in §11 is uniform integrability of the depth-weighted measures in the specified model. It recovers total length when the two limits commute. The argument assumes convergence of totals and convergence at each fixed depth. It does not decompose general synthetic objects into cyclic blocks. For those objects the relevant comparison in §12 is the product formula with defect, with its own hypotheses.

