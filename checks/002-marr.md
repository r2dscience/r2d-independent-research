# Evaluation 002 · Reproduction and scope

[What must a closure carry forward?](../evaluations/002-marr.md) · [Python checks](check_002.py) · [Print edition](../print/R2D-Evaluation-002-Marr.pdf)

## Reproduce the results

From the repository root run the following command with Python 3.9 or later. It uses the standard library, operates offline and writes no files.

~~~sh
python3 checks/check_002.py
~~~

Use ordinary Python with assertions enabled. A successful run verifies the following results.

| Comparison | Result |
| --- | --- |
| 002.1, individual incidences | 9 field values, 7 products, 9 joint product and insertion readings |
| Product multiplicities | 3, 1, 1, 1, 1, 1, 1 |
| 002.2, unordered groupings | 123 / 231 / 312 and 132 / 213 / 321 |
| Vector cancellation in each group | Only 132 / 213 / 321 passes |
| Supplement, linear ranks | 4, 7, 9 |
| 002.3, differential identities | Both signs pass the exact coefficient checks |
| Two unit amplitudes after a cycle, scalar weight | 1 and 1 |
| Two unit amplitudes after a cycle, selected mixed weight | 2 and 1/2 |

The proofs in the evaluation establish the general claims under their hypotheses. The program independently enumerates the finite examples, checks the coefficients in the mode equations and integrates three numerical examples. It supplies no empirical data or formal proof-assistant verification.

## Sources and exact scope

The first public edition incorporates [Marr’s December 27 invitation](https://x.com/HunterWade/status/2137098473522499899) and both papers he identified. It replaces the earlier broad question about which comparisons a closure must retain with a specific comparison to his existing theorems.

- **FAP.** R. W. H. Marr, *From Availability to Projection*, version 4.1, December 15, 2026. The supplied PDF and Markdown establish the definitions, projection conditions and open question of factor extraction. The observer discussion also draws on [R²D Addendum 193](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-193-experience-is-retained-closure.md).
- **State.** R. Wade H. Marr, [*A State Is What the Next Operation Needs. Hidden State, Memory, and Predictive Models*](https://zenodo.org/records/23094755), version 1.1, September 16, 2026. See §3, especially Theorem 1 and equations 3–5, §§4–6, equations 6–20, and §9, equations 28 and 31.
- **Composition.** R. Wade H. Marr, [*From Closure to Composition. Recursive Compression, Operative Signature, and the Scaling of Differentiation*](https://zenodo.org/records/22797747/files/From_Closure_to_Composition.pdf?download=1), manuscript dated September 13, 2026. Paper 3 of the [projected electromagnetic grammar collection](https://zenodo.org/records/22797747), September 16. See §§3–3.1, 6–7.1, 9–11, especially equations 3, 4, 11–14, 17–19 and 26–29. [Author’s full-text companion](https://zenodo.org/records/22797747/files/From_Closure_to_Composition.txt?download=1).
- **R²D.** Josh E. Baker, [*We’ve Been Counting Backward*](https://r2dscience.github.io/r2d-canon-publication/introduction/), [*What survives replacement*](https://r2dscience.github.io/r2d-canon-publication/formal-verification.html#what-survives-replacement), [Addendum 186, §§2–4](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md) and the Lean declarations below.

The repository contains the evaluation and its checks. No third-party manuscripts or scripts are redistributed. References in the evaluation cite the manuscripts for Marr’s claims. The sampling results on the five places and the nine roles, the matched connection and the mixed field operator are the evaluator’s extensions.

### What follows from the Lean results?

- [BoundaryComposition.sufficient_read_iff](https://github.com/r2dscience/r2d-lean/blob/3b77d581aeb748ebc23269c8eda0a168ee1ccf5d/Addendum186/R2DFormalGen/BoundaryComposition.lean) is a factorization equivalence for a relation. For our chosen graph, each engagement is represented by zero or one answer pair. Equality of its rows is equivalent to Marr’s three deterministic conditions. The domain of uniqueness is the image of the read. The script verifies this on all $7^3$ single-engagement partial deterministic tables on three states with two possible outputs, for all $3^3$ readings into three labels. These are 9,261 finite examples. The proof for arbitrary sets is on page 2.
- [StableReading.lean](https://github.com/r2dscience/r2d-lean/blob/v0.1.0/PartI/R2DPartI/StableReading.lean) defines stability against every count test that respects the retained classes. See *stable_final*, *coarsest*, *mandatory* and *all_depths*. On a finite deterministic domain, use the label $(\eta,o)$ and assign count one to the unique transition with that output, if present. The constant test one detects absence or presence. Indicators of successor classes detect the renewed signature. A required present output belongs in the initial read. This gives the deterministic correspondence in the finite counted setting as well.
- [FivePlaces.lean](https://github.com/r2dscience/r2d-lean/blob/v0.1.0/PartI/R2DPartI/FivePlaces.lean) contains *finite_table*, *one_degree*, *one_final*, *whole_final* and *recovery*. The formal source distinguishes recovery of occupancies from their placements. The script constructs all fifteen assignments afresh and propagates integer path counts through depth 20. Matrix multiplication on page 4 proves the general formula. Requiring an immediate reversal to be excluded, counting distinct endpoints only or observing each intermediate step would change the problem.

These citations identify published Lean results used in the analysis. No new Lean declaration is claimed for the cross-paper comparison. The checks in this repository use Python.

### Decoding a future versus updating a record

Marr’s distinction in *State* §3.2 is strict. Take three states $a,b,c$, one always available operation, constant output and updates $a\mapsto a$, $b\mapsto c$, $c\mapsto c$. Every future output sequence agrees. A record with $r(a)=r(b)=0$, $r(c)=1$ decodes the one behavioral class but fails to determine its own next value from zero. Our test includes this example. This is why the profile on page 2 explicitly retains the successor signature.

The same reasoning applies to an adaptive choice of the next engagement based only on retained history. An external choice made using an erased distinction must itself be accounted for. In the stochastic case, agreement of the law of outputs and agreement of the law of successors separately can miss their correlation. Marr’s equation 31 therefore retains the joint law. When each elementary realization has unit weight, dividing joint counts by a common row total gives the corresponding law. If totals vary, the normalized law can agree while counts differ. Supplying the row total recovers each joint count by multiplication.

### The two circuit comparisons

The script checks quarter-period and half-period maps for the unit LC circuit exactly at the 121 integer charge-current pairs from $-5$ through $5$. It additionally checks the extremal error formula and calibrated delay reconstruction numerically at three parameter choices. Marr’s delay formula requires unchanged free dynamics, a known clock and $\sin(\omega_0\delta)\ne0$. Near a singular delay the reconstruction can be exact and poorly conditioned at once.

*Composition* §6 gives a second, two-loop witness. In Marr’s notation set $Q_0=q_1=q_2=I_1=0$ and $g=L_2=1$. The two choices $I_2=\pm1$ give the same $(q_1,I_1,\tau,\mathcal U_{\rm supp})=(0,0,0,1/2)$, yet $\dot\tau=g(I_1-I_2)=\mp1$. Replacing support energy with the signed derivative yields another four-number record. For fixed model parameters the inverse is $q_2=q_1+Q_0-\tau/g$ and $I_2=I_1-\dot\tau/g$. The difference concerns which relation is retained, even at fixed coordinate count.

For the generalized interaction on page 6, take the equilibrium as zero. Use the positive inductance matrix $L$ and a fixed coupling. If $\ell=cLw$ and $x=wa$, then

```math
\ddot a+\Omega^2a=-g_pc(cw^TLw\,a-z).
```

The reciprocal parent force is $`g_p(cw^TLw\,a-z)`$. This is closure of a mode in a **joint** continuation. The child variables alone would still require the parent input. A switched connection also requires the accounting of switching work described in *Composition* equation 20. The program checks acceleration tangency exactly with $w=(1,1)^T$, three diagonal choices of $L$, 48 nonzero connection vectors and 25 pairs of initial positions for each. The analytic criterion permits arbitrary normal modes and arbitrary parent initial data within this ideal interaction family.

### Nine offices and delayed recovery

Equation 28 of *Composition* provides the order. The program independently permutes the row and column correspondences between digits and basis labels, and iterates every modular stride. Each table entry counts combinations giving the indicated number of distinct observation records.

| Distinct records after one, two and three samples | Number of combinations |
| --- | ---: |
| 7, 7, 7 | 36 full-turn cases |
| 7, 9, 9 | 264 |
| 7, 8, 9 | 24 |

For any nonzero stride modulo nine, the three-sample result implies that every signature carrying the present product and all subsequent sampled products distinguishes all nine positions. Otherwise two merged positions would agree on all three tests. This is an application of *State* §3.2. It concerns the given reading of the ordered list. It establishes neither uniqueness of the upstream grammar nor a transition law for an electromagnetic field. Equation 29 expressly reserves a new level of participation for an actual engagement.

## Original field calculations and their assumptions

1. The nine ordered role positions are Marr’s. The nine unit-amplitude test fields in one fixed Euclidean frame are my samples of the projected incidences. A dictionary assigning each function to a direction has yet to be given. The construction leaves every such assignment open.
2. Marr keeps the field $F$. I compare it with the single product $P$ and with a second product $X$ that requires an intermediate reference. Column $j$ denotes the plane dual to direction $j$ throughout. Reassigning a plane without its direction would change the comparison.
3. Grouping, equal weights, addition within a group and testing for zero vector part are conditions I add. The two partitions exhaust this finite problem only. The groups need no time ordering or underlying dynamics. No claim about the number of physical histories follows.
4. Marr retains a real scalar weight in §10. The enlarged operator family and the relative-amplitude test are proposals for explaining that choice. Mutual cross terms alone persist in the enlarged family. If the projection already requires unchanged grades under weighting, the scalar condition is supplied at the outset.
5. A modal amplitude ratio and Marr’s four-factor persistence ratio answer separate questions. None of the checks assigns values to his four factors.

## A general reading criterion

Hold the set of admitted complete records $S$ fixed. If a reading $g$ is all that persists, the later reading $h$ can be recovered precisely when it is constant on every fiber of $g$. The program implements this test as *factors*. If several later operations are allowed, apply it to their full list of answers, including whether an operation is available. Counting how many continuations exist can lose which ones they are.

For 002.1, $S$ consists of nine ordered pairs. For 002.2, $S$ consists of the two partitions. Its two records agree even on the list of all labeled incidences once the group membership is removed. Their answers differ as soon as simultaneous membership of the first two diagonal cells is requested. On this domain a yes/no answer is the smallest possible extra reading.

Compare [Addendum 140, §§8–10](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-140-compatibility-fingerprints-and-relational-persistence.md), [Addendum 204, §§1–3](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-204-when-can-the-ones-be-replaced-separately.md) and [Addendum 214, §§14–16](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-214-what-must-occur-together.md).

## Supplement · What changes when the positions carry arbitrary weights?

The nine individual basis samples in 002.1 are a particularly simple test. For a stronger question let a real matrix $M=(m_{ij})$ assign independent weights to all nine incidences. The weights are algebraic coefficients and may have either sign. Allow the linear readings

$$
P(M)=\sum_{ij}m_{ij}e_i(Ie_j),\qquad
X_v(M)=\sum_{ij}m_{ij}e_i v(Ie_j).
$$

**Claim.** The ranks of $P$, $(P,X_u)$ and $(P,X_u,X_v)$ are respectively $4,7,9$ whenever $u,v$ are nonparallel nonzero vectors.

**Proof.** The product table recovers the trace and three antisymmetric differences. The kernel of $P$ consists of the five-dimensional space of symmetric trace-free matrices. For a matrix in this kernel the identity

$$
e_i v e_j+e_j v e_i
=2(v_i e_j+v_j e_i-\delta_{ij}v)
$$

gives $X_v(M)=2I Mv$. In an orthonormal frame with first axis along $u$, imposing $Mu=0$ leaves a symmetric trace-free two-by-two block with two free coefficients. Requiring the matrix also to kill a nonparallel vector forces that block to vanish. Indeed, a block with rows $(r,s)$ and $(s,-r)$ has determinant $-r^2-s^2$. The ranks follow by subtracting the remaining kernel dimensions from nine.

The program verifies the ranks by exact rational elimination with $u=e_1+e_2+e_3$ and $v=e_1$. One insertion suffices for the nine isolated choices. Two independent references are necessary and sufficient for the unrestricted linear reconstruction in this family. The original two factors must remain accessible to perform an insertion.

## Mode calculations and their limits

In the orientation of §10, the scalar and trivector equations in the enlarged family have the coefficient matrix

```math
\begin{pmatrix}a&-b\\ b&a\end{pmatrix}
\begin{pmatrix}\nabla\cdot E\\ \nabla\cdot B\end{pmatrix}=0.
```

Its determinant is positive for $a\ne0$. The script checks all eighteen single-component spatial derivatives of $E,B$ separately on the two weight basis elements and on one mixture. Linearity in the derivatives and in the weight makes these coefficient checks exact. For the periodic modes it differentiates sine and cosine coefficients, checks both curl signs and verifies the quadratic expressions for radial and angular rates on three coefficient pairs.

For each sign, after removing the exponential $e^{sbqt}$, the coefficient pair undergoes a rotation at rate $-saq$. Over one cycle the growth factor is $e^{2\pi sb/|a|}$. The comparison cancels any common change of amplitude scale. Opposite curl signs, a common spatial frequency and nonzero initial participation of both modes matter. Two modes with the same curl eigenvalue would acquire the same factor, leaving their ratio unchanged for every $b$.

Fourth-order Runge–Kutta integration uses 2,048 steps for one cycle. The script compares the integrated coefficients and ratios with the analytic formulas to within a tolerance of $10^{-9}$. The calculation concerns a fixed two-mode subspace. Exponential growth with spatial frequency for one sign at $b\ne0$ prevents inferring stable dynamics for arbitrary fields from these examples. The comparison gives a selection criterion within the stated family.

## A concrete measurement comparison

For one physically specified closure, provide a row of independently defined measurements for each of $e_k,v_k,B_k,\omega_k$, including units, reference interval, uncertainty and the operation that identifies each factor. Define the return independently and specify which other phase relations must persist. Give the predicted outcome of varying one control before performing that comparison.

Agreement would support the proposed extraction for that configuration. Two configurations with the same scalar reading and different returns would identify a missing comparison. If the additional phase record separates them, the result would support Marr’s own distinction between numerical matching and coherent persistence.

**Status.** First public edition, December 27, 2026. Marr’s named results are credited in the analysis. The added tests and calculations are the evaluator’s responsibility. No endorsement by Marr or institutional review is implied.
