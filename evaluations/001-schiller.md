# What does a strand crossing count?

*Closure, entropy and mass in Christoph Schiller’s strand model*

**Josh E. Baker** · Evaluation 001 · December 26, 2026 · Revised December 27, 2026

**Work evaluated.** Christoph Schiller, *Testing a single law that yields general relativity, particle physics, and thermodynamics*, manuscript dated December 25, 2026, 41 pages. All page, figure and equation references below refer to this version. [Author's account of the model](https://www.motionmountain.net/quantumgravity.html).

On page 27, Schiller invites a challenge to the assumptions of his proposed law. I begin with a question his drawing makes unusually clear. What has to return before we can say that a rotation is complete?

In R²D, all geometries are projections of the same underlying counting structure. **Schiller’s strand geometry and the conventional spinor representation are equally legitimate.** The strands let us see the role of the surroundings in a comparison that a spinor records as a relative sign.

Counting how a record can be extended gives me Schiller’s horizon series one term at a time. His lepton mass estimate shows why the whole matters. **Three sets of histories can agree on the probabilities for any five stages yet give three different chances of completing all six.**

## 1. What returns after a complete rotation?

Schiller's strands are nonmaterial, have Planck radius and extend to the cosmological horizon. A crossing twist supplies one quantum of action, $\hbar$. He gives an individual strand no independent equation of motion. The relation to the surroundings is present from the beginning (pp. 5–10, Figures 1–4).

Consider the upper illustration in Figure 1. Turn the core once. Its orientation returns. With the distant attachments fixed, the tethers retain a distinction. After two turns they can be restored while keeping the core's final orientation fixed.

**The core has returned. Has its relation to the surroundings returned?**

In Recursively Realized Distinguishability (R²D), an enclosing boundary defines which differences survive a replacement. For $L$ binary places in the rotational representation of [Addendum 129](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-129-spinorial-sign-reversal-as-boundary-relative-closure.md), the two returns obey

$$
U(2\pi)=(-1)^L I,\qquad U(4\pi)=I.
$$

For odd $L$, compare the spinor with an unrotated reference. One turn reverses the relative sign. Two turns restore it. Schiller’s tethers preserve the same distinction between odd and even numbers of complete turns. If the attachments turn with the core, there is no relative twist.

The spinor gives a compact rule for the sign. The tethers show what must stay fixed for the comparison to have meaning. The two-turn return alone leaves the physical reference open. What observation would identify it with the cosmological horizon, as Schiller proposes?

<!-- page -->

## 2. How do two alternatives become e?

In Appendix A, Schiller starts with two signs of a crossing. A strand from a more distant ring can also cross above the central area. He gives the contribution from ring $n$ as

$$
p_1=\frac{1}{2!},\qquad
p_n=\frac{p_{n-1}}{n+1}=\frac{1}{(n+1)!}\quad(n\geq2).
$$

Adding these contributions gives his equations (A2)–(A4), pp. 28–29,

$$
N=2+\frac1{2!}+\frac1{3!}+\cdots=e.
$$

The logarithm of this mean is one. Schiller separately assigns the minimum area $4\ell_P^2$, where $\ell_P^2=G\hbar/c^3$. The proposed identification gives $\Delta S/k_B=\Delta A/(4\ell_P^2)$. The factorial series supplies the unit logarithmic increment. The area calibration enters earlier.

### The same comparison from binary multiplicity

In R²D a multiplicity counts the realizations that can replace one another at a stated reading. Give $2m$ places two marks each. Let $k$ be the excess of the number of plus marks over $m$. The middle reading and its immediate neighbor have multiplicities

$$
W_m(k)=\binom{2m}{m+k},\qquad
\frac{W_m(0)}{W_m(1)}=\frac{m+1}{m}.
$$

For one normalized unit, take $m$ such comparisons and admit every joint assignment. The ratio of the two complete counts is then

$$
R_m=\left(\frac{W_m(0)}{W_m(1)}\right)^m
=\left(1+\frac1m\right)^m\longrightarrow e.
$$

This is the unit case of the comparison in [Addendum 200, §§2–3](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-200-what-does-the-gravitational-horizon-count.md). Full joint admission does real work. If every place repeats the very same assignment, the ratio occurs only once and tends to one.

The common limit is familiar. The useful result is stronger. At every finite $m$, I can reorganize the binary count so that it has two guaranteed contributions followed by a succession of optional contributions. Each optional term converges to the corresponding term in Schiller's calculation.

**Which feature of a record earns it one more continuation?**

<!-- page -->

## 3. A finite correspondence

Take all records of length $m$ on labels $1,\ldots,m$. Repeated labels are allowed. A record admits a cut after $k$ places if the first $k$ labels are strictly increasing. The empty cut and the cut after the first place always qualify. A cut is a possible additional mark on the record.

**Theorem 001.1.** The mean number of admissible cuts per record equals $R_m$ exactly. The contribution of cut $k$ converges to $1/k!$ for each fixed $k$.

**Proof.** Choose the $k$ labels before the cut. Their order is fixed. Fill the other places freely. Thus the fraction of records admitting this cut is

$$
a_{m,k}=\frac{\binom{m}{k}m^{m-k}}{m^m}
=\frac{1}{k!}\prod_{j=0}^{k-1}\left(1-\frac{j}{m}\right).
$$

The product tends to one for each fixed $k$. Summing over cuts counts each admissible pair of record and cut once. The mean is

$$
F_m=\frac{\sum_{k=0}^m\binom{m}{k}m^{m-k}}{m^m}
=\frac{(m+1)^m}{m^m}=R_m.\qquad\square
$$

For $m=2$ the four records are $11,12,21,22$. Each admits the first two cuts. Only $12$ admits the third. Nine marked records divided by four unmarked records give $9/4$, exactly the binary comparison $(6/4)^2$.

### A reversible way to see the count

Allow one extra symbol, a star. In any word of length $m$, first list the positions of its stars in increasing order. Mark the cut. Then copy the remaining symbols in their original order. For example,

$$
(3,\star,1,\star)\quad\longleftrightarrow\quad(2,4\mid3,1).
$$

To recover the original, put stars in the positions before the cut and fill the gaps from the symbols after it. This gives a one-to-one correspondence at every finite size.

The binary comparison supplies the ratio. I supplied the ordered labels and the cut rule. The next step is to identify what in a strand weave could do the work of that rule.

<!-- page -->

## 4. What would the weave have to preserve?

The fraction of successful records that also admit the next cut is

$$
\frac{a_{m,k+1}}{a_{m,k}}
=\frac{m-k}{m(k+1)}
\longrightarrow\frac{1}{k+1}.
$$

For ring $n$, take the limit of $a_{m,n+1}$. The first two cuts account for the initial two. The next cut contributes $1/2!$ in the limit. Each successive cut gives the next factorial term.

### A sufficient condition for the ring calculation

Suppose the strand geometry supplies $n+1$ distinct ranks, all relative orderings carry equal total multiplicity, and the central crossing selects one prescribed ordering. Exactly one of the $n+1$ insertion positions of the last rank extends the successful order. This gives Schiller's recurrence even at finite rank. Independent fluctuations are unnecessary.

The requirement to traverse the inner rings establishes nesting. Nested sets can have many different relative sizes. **Which symmetry of the weave makes the remaining insertion positions equally numerous?**

Fix the exterior conditions. Of the records that succeed at ring one, how many also succeed at ring two? Equation (A3) requires a fraction of $1/3$. An explicit symmetry permuting three equally large classes, just one of which succeeds, would explain this factor. Unequal classes would direct attention to their actual weights.

### From one area to a whole horizon

Let $H_j>0$ count whole-horizon records after $j$ area increments. Require each record to restrict to one preceding record. Average over all preceding records, including those with zero extensions. Then

$$
K_j=\frac{H_j}{H_{j-1}},\qquad
\ln\frac{H_M}{H_0}=\sum_{j=1}^{M}\ln K_j.
$$

Here $K_j$ is the mean compatible extension count of [Addendum 208, §2](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-208-multiplicity-before-gravitational-area.md). If $K_j\to e$, the logarithmic growth per increment tends to one. That recovers the leading area coefficient at the stated calibration. Correlations between areas are allowed.

The physical test is whether the local average counts those whole-record extensions. The same issue arises for R²D's joint comparison in [Addendum 202, §§3–5](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-202-recursive-replacement-before-gravitational-entropy.md). A shared reference alone cannot settle it.

<!-- page -->

## 5. Can six local counts bound a lepton mass?

Schiller gives the mass hierarchy a concrete combinatorial interpretation. A lepton with six tethers must pass through six specified intermediate configurations. Each has $6!=720$ arrangements. Figure 11 and equation (6), pp. 21–22, propose an upper scale

$$
\frac{m_{\mathrm{P}}}{2}\cdot 720^{-6}\ \simeq\ 44\ \mathrm{GeV}/c^2,
\qquad m_{\mathrm{P}}=\sqrt{\hbar c/G}.
$$

Schiller explains why the time required for rotation could reduce this estimate and leaves the individual masses for further calculation. My question concerns the fraction of complete configurations before introducing the clock.

**Proposition 001.2.** Even the distributions of every five of the six readings together leave the required six-reading fraction undetermined.

**Proof.** Write $q=720$. At each step label the required arrangement zero and label the others arbitrarily by the remaining residues modulo $q$. Give each admitted six-tuple equal weight within its catalog.

| Admitted records | Fraction of records with six zeros |
|:---|:---:|
| All six-tuples | $q^{-6}$ |
| Sum of the six labels equals zero modulo $q$ | $q^{-5}$ |
| Sum of the six labels equals one modulo $q$ | $0$ |

Fix any five labels. In the first catalog the remaining label has $q$ choices. In each restricted catalog it has exactly one. Every specified five-tuple therefore has normalized weight $q^{-5}$ in all three catalogs. The complete zero record occurs once in each of the first two catalogs and is absent in the third. $\square$

This extends the missing joint count of [Addendum 207, §6](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-207-occupancy-before-observation.md). The three catalogs test what follows from counting arrangements alone. They make no claim about actual strand motion.

### A route to the proposed bound

Among records with the first $j-1$ steps correct, count the fraction that also admit the required step $j$. If every such fraction, including the first, is at most $1/720$, their product is at most $720^{-6}$. A smaller fraction at one step can also offset a larger one elsewhere.

Schiller's tether geometry is especially useful here. It identifies the six places at which to attempt the count. A bound on the joint fraction and a separate derivation of the rate scale would give the estimate a quantitative foundation.

<!-- page -->

## 6. What else does the geometry make visible?

### Short-time action

Section 5, p. 12, includes the surrounding vacuum in every comparison of motions. That decision matters. Parallel segments can pack more closely, and Schiller argues that a smaller collective rearrangement is more probable. He then infers a minimum number of crossing twists over a short interval.

Fix the endpoints and interval. Let $M(r)$ count compatible histories with $r$ twists. One rearrangement involving few strands may have fewer compatible histories than a larger rearrangement. A count of the affected strands alone does not compare the two values of $M$.

In R²D, probabilities express relative multiplicities. To recover a strict minimum rule from this argument one must also explain why alternatives with higher action disappear from the relevant reading, or specify a limit in which their contribution vanishes. A preference and a minimum make different predictions.

### The three interactions

Figures 6–7 associate twists, pokes and slides with the three gauge interactions. Equations (1)–(2), p. 15, make the poke correspondence particularly concrete. Multiplication of $\tau_j=i\sigma_j$ gives, for example,

$$
\tau_x^2=-I,\qquad \tau_x\tau_y=-\tau_z,\qquad
\tau_y\tau_x=\tau_z.
$$

This captures the difference between performing the same two operations in opposite orders. The fixed generators give eight signed elements under multiplication. Their real span with the commutator gives the Lie algebra $\mathfrak{su}(2)$. Schiller extends the rotations to arbitrary angles to obtain the continuous group.

A useful further test would keep this algebra fixed and vary the allowed couplings to a tangle. Which feature of the geometry forces the observed difference between left and right? That would separate the achievement of representing the algebra from the explanation of the physical interaction.

### Assessment

The binary count gives Schiller’s factorial series in the limit. For the six tethers, agreement on every five stages still permits a complete success fraction of $0$, $720^{-6}$ or $720^{-5}$. **The enclosing relation determines which extensions count together.** The six local counts alone cannot establish the proposed bound.

The rings tell us where to test the relation. Schiller’s recurrence requires one in three successes at ring one to extend to ring two. Equally weighted rank orders would suffice. **With the exterior fixed, what in the weave gives that one-in-three fraction?**

[Finite checks and scope](../checks/README.md) · [Series introduction](../README.md) · [R²D counting foundations](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md)

[Print edition](../print/R2D-Evaluation-001-Schiller.pdf) · [Exact arithmetic checks](../checks/check_001.py)
