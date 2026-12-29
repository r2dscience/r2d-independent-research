# What must a closure carry forward?

*R. Wade H. Marr on state, recursive composition and physical participation*

**Josh E. Baker** · Evaluation 002 · December 27, 2026 · Revised edition

Two preparations of an ideal circuit with an inductor and a capacitor (an LC circuit) have exactly the same charge and stored energy. A quarter of a cycle later, their charges differ. At half a cycle from the start, the charges agree. I can sample every half-cycle for as long as I like and predict every reading exactly. Would I trust the same record a quarter-cycle from now?

Marr gives the answer in [*A State Is What the Next Operation Needs*](https://zenodo.org/records/23094755). He then drew my attention to a five-place example in R²D. Fill five places with A’s and B’s. Keep both letters present and A in the majority. From four A’s I can change any one of four places. From three A’s I can change only two. I followed each choice one step further, allowing a change to be undone.

**Each start gives eight paths of two changes. Those eight paths reach five distinct endpoints from the first start and seven from the second.** After three changes the first start gives thirty-two paths and the second gives sixteen.

Changing what we ask of a record changes what it must retain. In [*From Closure to Composition*](https://zenodo.org/records/22797747), Marr proves a criterion for carrying an operation through such a record. He also constructs a circuit in which the act of connecting a third resonator changes which distinctions the next operation requires.

## 1. What survives a change of description?

**Marr’s geometry is as legitimate as the conventional vector description of electromagnetism.** In R²D, all geometries are projections of the same underlying counting structure. The conventional description displays the electric and magnetic fields separately. Marr brings them together in one expression. Can we recover both fields and all four of Maxwell’s equations in empty space?

My first reading of *From Availability to Projection* ended by asking which substitutions a further operation must refuse. Marr’s deterministic criterion is exactly the R²D continuation test when the record must preserve which engagements are allowed, the output and the next record. Which operation does the physical enclosure require?

In [*We’ve Been Counting Backward*](https://r2dscience.github.io/r2d-canon-publication/introduction/), I call it an epiphenomenological (EP) projection error to give the reconstruction of an organizing relation causal priority over that relation. A perfectly predictive record can tempt us into precisely this error. The circuit makes it tangible. Knowing every sampled charge supplies no current to a third resonator.

**Works examined.** R. W. H. Marr, *From Availability to Projection* (FAP), supplied version 4.1, December 15, 2026. R. Wade H. Marr, *A State Is What the Next Operation Needs*, v1.1, September 16, 2026 (*State*), and *From Closure to Composition*, September 13, 2026 (*Composition*), paper 3 in the September 16 Zenodo collection. [Marr’s invitation to compare the derivations](https://x.com/HunterWade/status/2137098473522499899).

<!-- page -->

## 2. Where the two theorems coincide

Marr’s Theorem 1 (*State*, §3.1, equations 3–4) and the operative-signature theorem (*Composition*, §3.1) concern a deterministic operation that may be unavailable at some states. Write $r(s)$ for the retained signature. At state $s$ let $E(s)$ be the set of admitted engagements. Each admitted $\eta$ gives a required output $o_\eta(s)$ and a new state $U_\eta s$.

**Marr’s criterion.** Whenever $r(s)=r(t)$, the following must hold.

$$
\begin{aligned}
E(s)&=E(t),\\
o_\eta(s)&=o_\eta(t) &&(\eta\in E(s)),\\
r(U_\eta s)&=r(U_\eta t) &&(\eta\in E(s)).
\end{aligned}
$$

The first condition preserves permission to proceed. The second preserves the answer. The third preserves the record from which the next step is taken. These are necessary and sufficient. On each signature choose any representative to define the three answers. They are independent of that choice and unique on the image. Induction gives agreement through every finite admitted sequence.

### One relation expresses all three conditions

In Recursively Realized Distinguishability (R²D), [Addendum 186, §2](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md) asks which realizations can replace one another under a given enclosing comparison. I choose the following continuation profile for this comparison.

```math
P_r(s)=\{(\eta,o_\eta(s),r(U_\eta s))\mid\eta\in E(s)\}.
```

**Correspondence.** Substituting this profile into (186.6) gives exactly Marr’s test.

**Proof.** For each $\eta$, absence of a triple means refusal. Otherwise there is exactly one output and one successor signature. Equal profiles therefore give all three equalities. The three equalities in turn give identical sets of triples. $\square$

This identifies the comparison required for the equivalence. Merely listing possible outputs loses which engagement produced them and what can happen next.

The Lean theorem [sufficient_read_iff](https://github.com/r2dscience/r2d-lean/blob/3b77d581aeb748ebc23269c8eda0a168ee1ccf5d/Addendum186/R2DFormalGen/BoundaryComposition.lean) proves the general factorization used here. The choice of $P_r$ and the comparison with Marr are made in this evaluation. A final distinction matters here. Marr’s minimum state groups realizations by their responses to every required finite test (*State*, §3.2). A richer record may decode that minimum perfectly and still fail to update its own extra entries.

<!-- page -->

## 3. The missing sign

Marr’s example is an ideal, undriven, lossless circuit with fixed inductance $L$ and capacitance $C$ (*State*, §§4–6). With charge $q$ and current $I$, retain the record

$$
r(q,I)=(q,W),\qquad W=\frac{q^2}{2C}+\frac{LI^2}{2},
\qquad \omega_0=\frac1{\sqrt{LC}}.
$$

Where $W>q^2/(2C)$, precisely two states have this record. Their currents are $`\pm I_*`$, with $`I_*=\sqrt{(2W-q^2/C)/L}`$. The same circuit equation $\ddot q=-\omega_0^2 q$ gives the two possible charges after time $\tau$.

$$
q_\pm(\tau)=q\cos\psi\ \pm\frac{I_*}{\omega_0}\sin\psi,
\qquad\psi=\omega_0\tau.
$$

A point prediction from $r$ is identical for both preparations. Its larger absolute error must be at least half their separation. The midpoint attains that bound, giving Marr’s exact worst-case error on the pair.

$$
\min_z\max_\pm |z-q_\pm(\tau)|
=\frac{I_*}{\omega_0}|\sin\psi|.
$$

For $L=C=1$, start at $q=0$ with currents $+1$ and $-1$. The record is $(0,1/2)$ in both cases. At a quarter-cycle the charges are $+1$ and $-1$. Even an exact measurement leaves a minimum worst-case error of one.

### Three ways to change the question

**Change the schedule.** At integer half-periods the update is $(q,W)\mapsto((-1)^nq,W)$. These updates compose by adding the integers. Requesting signed current breaks that agreement even on this schedule.

**Retain a different comparison.** A second charge reading made a quarter-period earlier gives $I(t)=-\omega_0 q(t-\pi/(2\omega_0))$. An entire history spaced at half-periods fails to supply the same distinction.

**Change the output.** The pair of possible charges is an exact answer to a set-valued question. Predicting the charge of this preparation requires the missing sign at every lag with nonzero sine.

Marr has located the failure precisely. More digits in the original record leave its two realizations together. A suitably placed second reading separates them.

<!-- page -->

## 4. The same question at five places

In [What survives replacement](https://r2dscience.github.io/r2d-canon-publication/formal-verification.html#what-survives-replacement), five labeled places contain both A and B, with A in the majority. There are five assignments of $4A,1B$ and ten of $3A,2B$. All fifteen realize one enclosing identity.

Allow any other compatible assignment. Every starting assignment has fourteen alternatives. Now permit exactly one place to change while retaining the same enclosing identity. In the first profile any of four A’s can change. In the second either of two B’s can change. Each admitted change switches profiles. These are the counts in [FivePlaces.lean](https://github.com/r2dscience/r2d-lean/blob/v0.1.0/PartI/R2DPartI/FivePlaces.lean).

### An additional comparison inspired by Marr’s circuit

Count complete paths of successive one-place changes. Keep the order, allow an immediate reversal, and count different paths separately even if they finish in the same assignment. These are comparisons of possibilities. No clock or motion is assumed.

**Two-step result.** For the two starting profiles in the order above, let $N_j$ be the column of numbers of paths of length $j$. The matrix entries count ways from each row profile into each column profile.

```math
M=\begin{pmatrix}0&4\\2&0\end{pmatrix},\qquad
M^2=8\,\mathrm{Id},\qquad N_j=M^j\binom{1}{1}.
```

Consequently for every $m\ge0$,

$$
N_{2m}=8^m\binom{1}{1},\qquad
N_{2m+1}=8^m\binom{4}{2}.
$$

After one change the answers are four and two. After two they are eight and eight. After three they are thirty-two and sixteen. Every two-step block restores the starting profile, and every assignment in that profile admits the same number of further paths.

**The same enclosing identity carries the count at every even length. No list of those even counts determines the next odd count.**

Marr’s circuit advances a state deterministically. The five-place relation branches. Here the deterministic operation advances the count vector. If we request only the total after each pair of changes, the scalar update $n\mapsto 8n$ is exact. Request the intervening total and that same reduction fails.

[FivePlaces.recovery](https://github.com/r2dscience/r2d-lean/blob/v0.1.0/PartI/R2DPartI/FivePlaces.lean#L162) establishes the distinction between the original comparison rules. The even and odd formulas are deductions in this evaluation.

<!-- page -->

## 5. Eight ways to do what?

Start with $AAAAB$. Choose one of four A’s to change, then choose one of the two B’s. Four of the eight paths undo the first change. Each other path leaves the lone B in a different place. There are **five distinct endpoints**.

Start with $AAABB$. Choose one B, then choose one of the four A’s. Two paths undo the first change. Each other path exchanges one of the original B’s with one of the original A’s. There are **seven distinct endpoints**.

The count eight answers the path question exactly. It loses both the number of different endpoints and the number of exact returns. The original assignment must be available for comparison if an exact return is required.

### One identity, two profiles, fifteen placements

Suppose I ask about a particular place. In $AAAAB$ a change at place five would remove the only B. In $AAABA$ a change at place five is admitted. The same occupancy now fails Marr’s first condition, admission.

Knowing the full set of admitted places recovers the assignment. A set of size four names precisely the A’s. A set of size two names precisely the B’s. On this common domain the minimum number of distinguishable classes therefore grows from one for whole replacement counts, to two for one-place counts, to fifteen for the five named admission tests.

The three counts of classes follow from the enclosing comparison. The observer can read each of the fifteen assignments with perfect accuracy and still have no basis for choosing among those three requirements from the assignments alone.

### When a probability law preserves less than a count

Marr also treats finite stochastic continuation (*State*, §9, equations 28 and 31). Suppose we choose uniformly among the permitted one-place changes. The next occupancy switches with probability one from either profile. If only the enclosing identity is read, the represented law has one outcome with probability one. Its normalization erases the difference between four and two.

Both calculations are exact. They answer different questions. [Addendum 186, §4](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md) retains extension multiplicities when the next comparison uses them. An enclosing operation that must supply three distinct alternatives can proceed from the four-choice profile alone. **A normalized law cannot tell us whether a third alternative exists when the alternatives share one reading.**

<!-- page -->

## 6. When does a closure become a participant?

Marr distinguishes two kinds of composition. Suppose $r$ carries an operation and $p$ carries the resulting update with the same requirements. Substituting one equation into the other gives (*Composition*, §10.1, equation 26)

$$
rU=\bar U r,\quad p\bar U=\widehat U p
\quad\Longrightarrow\quad (p\circ r)U=\widehat U(p\circ r).
$$

This proves that two changes of representation compose. To give a completed closure a new physical role, Marr supplies a further interaction. His third resonator is the most informative example in the three papers.

Two coupled loops have charge deviations $x$, inductance matrix $L$ and restoring matrix $K$. On one normal mode $Kw=\Omega^2 Lw$, the motion $x=wa$ requires only $a,\dot a$. Adding a third resonator through loop two generally drives the child out of this plane. The old coordinates decode the prepared state exactly at connection. The isolated mode equation then ceases to carry its continuation (*Composition*, §§6.2–7).

### A coupling that preserves the child mode

In Marr’s example an interaction through a single loop disturbs the original mode. Can a new interaction preserve it and still do work on the child?

I vary Marr’s coupling in equation 17. Let $z$ be the parent coordinate and take the interaction energy $V_p=g_p(\ell^T x-z)^2/2$ with $g_p>0$ and fixed nonzero $\ell$. Keep the parent variables in the joint state.

**Mode criterion.** For arbitrary parent initial data, the child plane remains invariant exactly when $\ell$ is proportional to $Lw$.

**Proof.** On the plane the child acceleration is

```math
\ddot x=-\Omega^2 wa-g_p L^{-1}\ell\,(\ell^Twa-z).
```

As $z$ varies, the second term stays along $w$ exactly when $L^{-1}\ell$ does. This condition also suffices for all subsequent motion by uniqueness of the linear evolution. $\square$

For equal unit inductances and the in-phase mode $w=(1,1)^T$, a connection to loop two alone fails. A connection to the sum of the charges succeeds. The force on the parent is $g_p(\ell^T x-z)$, so the coupling is reciprocal. This is an ideal interaction model. Implementing the summed connection is a separate circuit-design problem.

<!-- page -->

## 7. Where do the two threes come from?

**The agreement in §2 concerns what a record must preserve once an operation is given.** I now turn to a separate claim in *From Availability to Projection*. Which features of Marr’s electromagnetic geometry follow from the relations he requires?

In FAP, Availability $Q$ is the invariant condition for articulation. An Address is the orientation through which a distinction returns. Observer, instrument and measurement are themselves occurrences within this relation. Marr writes $`Q^*=R_k[Q^*]`$ for a return through transformation (§4, p. 4). One R²D model separates the realization $x$ from its identity at boundary $B$. A return $U_k$ can change $x$ while preserving its class under $\pi_B$. For a finite set of admitted realizations,

$$
\pi_B(U_k x)=\pi_B(x),\qquad W_{B,i}=|\pi_B^{-1}(i)|.
$$

The multiplicity $W_{B,i}$ counts the realizations of one distinction. The map records what the enclosing relation preserves. Equating $Q$ with this count would already assume a classification that Availability alone leaves unspecified.

Marr uses *Awareness* for the invariance of $Q$. For an observer, R²D distinguishes retained experience from an introspective comparison of that retention ([Addendum 193](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-193-experience-is-retained-closure.md)).

### Three functions and nine roles

In FAP §§3–4, formation introduces a distinction, modulation relates it to the whole, and containment retains the relation. Marr’s argument concerns three dependencies in one operation. A single mechanism could serve all three.

He then requires each function to initiate, modulate and stabilize in its own right. This gives exactly nine ordered roles. Does the persistence of the whole require all nine to remain separately readable? We can test that question for one specified traversal. First we need the projection.

### Three spatial directions

Marr gives a separate, exact argument in §§6–8. A direction belongs to a finite-dimensional vector space $V$. An oriented relation between two directions belongs to $\Lambda^2 V$. Faithful linear comparison in both directions on the **full spaces** gives

$$
n=\dim V=\dim\Lambda^2 V=\frac{n(n-1)}2,\qquad n(n-3)=0.
$$

Three is the unique positive dimension. In four dimensions, four independent directions could still be represented faithfully among six independent plane elements. Two would remain outside that image. Marr explicitly excludes this surplus (p. 7).

Marr’s geometry makes the choice of three dimensions a question we can investigate. Which enclosing requirement selects oriented pairs for containment and requires every independent plane element to participate?

<!-- page -->

## 8. Where do the nine positions go?

Marr distinguishes nine incidences from the eight dimensions $1+3+3+1$ of the algebra (FAP, §§8–9, pp. 8–9). I can make his distinction explicit and ask which incidences a subsequent operation can still resolve.

Fix an oriented orthonormal frame $e_1,e_2,e_3$ in Euclidean three-space. Write $I=e_1e_2e_3$. Then $I^2=-1$ and $I$ commutes with each vector. Count each ordered choice of a direction $e_i$ and a plane $Ie_j$ once. This samples the projected incidences. Assigning individual recursive functions to particular axes would require an additional rule.

**Proposition 002.1.** On these nine records the field $F_{ij}=e_i+Ie_j$ has nine distinct values. The single geometric product $P_{ij}=e_i(Ie_j)$ has seven.

**Proof.** The vector and bivector parts of $F$ recover the two choices separately. In the product use $e_i^2=1$ and $e_ie_j=-e_je_i$ for unequal indices. This gives

$$
(P_{ij})=
\begin{pmatrix}
I & -e_3 & e_2\\
e_3 & I & -e_1\\
-e_2 & e_1 & I
\end{pmatrix}.
$$

The reading $I$ has multiplicity three. Each signed direction has multiplicity one. Marr retains $F$ in his field equation. I introduce $P$ to test what multiplication alone preserves on this sample. $\square$

### When do the three alternatives matter?

A later comparison $h$ can be recovered from a reading $g$ exactly when $g(x)=g(y)$ implies $h(x)=h(y)$. Indeed, assign each reading the answer from any representative. The implication makes that answer well defined. Conversely, a function of one reading can give only one answer ([Addendum 140, §8](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-140-compatibility-fingerprints-and-relational-persistence.md)).

Any operation on the completed product alone gives the same answer on the diagonal. Now allow a reference $u=e_1+e_2+e_3$ between the original factors. The diagonal answers become

$$
X_{ii}=e_i u(Ie_i)=I(2e_i-u).
$$

All three differ. This changes the operation. Rebracketing the original product could never do it. Together $P$ and $X_{ij}=e_i u(Ie_j)$ recover every record, and any record sufficient for this new comparison must distinguish the three diagonal cases.

**The ordered pair and Marr’s unified field distinguish the same nine choices.** My product comparison merges three of them. It shows why the distinction between the two parts of Marr’s field matters. Which choices must the next step in his traversal distinguish?

<!-- page -->

## 9. Marr’s own order of return

Marr supplies a more revealing test than my inserted reference. In *Composition*, §11, equation 28, he gives the following traversal of nine roles, which he calls the NONAVE.

$$
39\to69\to99\to96\to66\to36\to33\to63\to93\to39'.
$$

For this calculation only, identify $39'$ with $39$ at the same level, and call one step $T$. Code the digits $3,6,9$ on each axis as $1,2,3$. This is my correspondence between his labels and the table. The step advances a position in the list. It supplies no electromagnetic evolution law.

The records $99,66,33$ all give $I$ in the product table. After one step they give

$$
P(96)=e_1,\qquad P(36)=-e_3,\qquad P(63)=e_3.
$$

The three answers separate immediately. One product cannot renew itself. Two successive products recover every original position. Sampling once per complete traversal instead makes the single product sufficient.

### Is the result an accident of the labels?

**Sampling result.** Choose any independent permutations of the row and column codes. At any stride $k$ that is not a multiple of nine, three successive product readings determine the position. At multiples of nine, a single product closes and all seven classes persist.

**Proof.** Number the positions from zero modulo nine. Only the three diagonal positions $D$ share a product. If distinct starts $x,y$ agree for three readings, the three distinct positions $x,x+k,x+2k$ must all lie in $D$, and likewise for $y$. The two triples must each exhaust $D$. Thus translation by $y-x$ preserves $D$.

A three-element set with a nonzero translational symmetry on this cycle must be spaced every third position. The three possibilities are

$$
(39,96,33),\qquad(69,66,63),\qquad(99,36,93).
$$

Each repeats a row. A diagonal uses every row once, even after relabeling. This is impossible. Full turns leave all positions fixed. $\square$

Of 288 choices of coding and nonzero stride modulo nine, 264 need only two samples. The other 24 need three. This is the finite counterpart of Marr’s delay reconstruction. Equation 29 makes a further distinction. A return to the first role at a **new** level requires an actual parent engagement. Repeating the list supplies none.

<!-- page -->

## 10. What must occur together?

Marr shows that two unit responses can combine to give squared magnitude four or zero (*Composition*, §7.1). I test joint participation another way, following [Addendum 214, §§14–16](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-214-what-must-occur-together.md). Set the traversal aside. Partition the nine positions into three groups. Within each group the positions participate together, using every row and column once. Hold the diagonal correspondence fixed. The groups have no time order. Marr’s nine roles alone impose no such grouping.

![In the left grid all three circled diagonal positions belong to A. In the right grid they belong to A, C and B. Each letter occurs once per row and column.](assets/marr-incidences.png)

Each letter marks one group. The circles show the three occurrences of $I$. Read across the first row in either diagram to fix the group names.

**Proposition 002.2.** Exactly two groupings satisfy the rule, up to naming the groups. Both preserve every individual incidence and the complete product tally. Exactly one cancels the vector part of the products within every group.

**Proof.** Read a group by listing its column in rows 1, 2 and 3. It is a permutation. Each of the six permutations has exactly two disjoint partners, obtained by cycling all three column labels in either direction. These partners are also disjoint from each other. Each partition is counted three times, giving $6/3=2$.

Sum the three fields within any group. The answer is always $u+Iu$. Now sum the three products within each group using the table on page 8. In order $A,B,C$ the answers are

$$
\text{Left}\quad (3I,-u,u),\qquad
\text{Right}\quad (I,I,I).
$$

Both totals are $3I$. Only the right arrangement cancels the vector contribution in each group. $\square$

The complete tally has multiplicity two on this domain of groupings. A single question separates them. **Do positions $(1,1)$ and $(2,2)$ participate together?** If each group must return without a residual direction, the answer is forced. If only the whole must return that way, both arrangements remain available.

The next Address determines whether the cancellation must occur within each group or across the whole. The same nine individual records support both comparisons.

<!-- page -->

## 11. Which return selects the field equation?

Marr retains local, linear, first-order differentiation with scalar relative weight. With his orientation and normalization, $(\partial_t+\nabla)(E+IB)=0$ gives $\nabla\cdot E=\nabla\cdot B=0$, $\dot E=\nabla\times B$ and $\dot B=-\nabla\times E$. The four source-free Maxwell relations follow by grade separation (FAP, §10, pp. 9–11).

Marr observes that a purely pseudoscalar weight decouples the two renewals. I allow a mixture to see whether mutual renewal alone selects his equation. Take real constants $a\ne0,b$ and write

$$
D_{a,b}=\partial_t+(a+bI)\nabla .
$$

Use $\nabla E=\nabla\cdot E+I(\nabla\times E)$ and likewise for $B$. The weight is invertible since $(a+bI)(a-bI)=a^2+b^2$. Thus $D_{a,b}F=0$ retains both divergence constraints. Its remaining grades give

$$
\dot E=a\nabla\times B+b\nabla\times E,\qquad
\dot B=-a\nabla\times E+b\nabla\times B.
$$

Both mutual terms survive. I test a joint return on a two-mode subspace.

**Proposition 002.3.** Within this family, two opposite curl modes of the same spatial frequency, initially equal in nonzero amplitude, return with equal amplitudes after one phase cycle exactly when $b=0$.

**Proof.** On a periodic interval of length $2\pi/q$, choose $q>0$, $s=\pm1$ and

$$
h_s(z)=(\cos qz,-s\sin qz,0),\qquad \nabla\times h_s=sq h_s.
$$

These divergence-free modes are orthogonal over the period. Expand $E=\sum_s x_s h_s$ and $B=\sum_s y_s h_s$. Each pair satisfies

$$
\dot x_s=sq(bx_s+ay_s),\qquad \dot y_s=sq(by_s-ax_s).
$$

The phase of $(x_s,y_s)$ turns at $-saq$. Differentiating $A_s^2=x_s^2+y_s^2$ gives $2sbq A_s^2$. At the common phase return $\tau=2\pi/(|a|q)$,

```math
\frac{A_+(\tau)}{A_-(\tau)}=\frac{A_+(0)}{A_-(0)}\,e^{2bq\tau}.
```

Equality returns exactly at $b=0$. $\square$

Take $a=q=1$ and $b=\ln 2/(2\pi)$. Both phases return. Unit amplitudes become $2$ and $1/2$. **Requiring their relative strength to return selects Marr’s scalar weight.** This added comparison survives any common rescaling. It leaves the value of $a$ to calibration.

<!-- page -->

## 12. What should we test together?

Marr’s three papers separate the identity of a closure, the record sufficient for its continuation and the interaction that gives it a further role. His flute and trombone can share a fundamental frequency and retain distinct harmonic signatures. A tuning comparison accepts either sound. An ensemble may require one instrument’s particular pattern of harmonics.

In FAP (§§12–13) *coupling density* describes how coherently nested closures participate. *Harmonic signature* describes the persistent pattern of phase relations by which a closure remains identifiable. The two-mode result on the preceding page shows why it matters to specify whether a comparison also retains relative strength.

### A concrete measurement question

FAP §11 distinguishes the operative Address from a numerical reading of it. Marr’s persistence ratio uses motive coupling, progression rate, containing strength and containment rate.

$$
T_k=\frac{|e_kv_k|}{|B_k\omega_k|}.
$$

The products require matched units and a nonzero denominator. Marr leaves general extraction across configurations open. Neither the traveling-wave relation $|E|=c|B|$ nor our two-mode amplitude ratio specifies the four factors.

I would begin with the two connections in §6 of this evaluation. Hold the initial child mode fixed. Specify the four readouts at one Address, the calibration and the required return independently. Does the selected comparison distinguish the connection that preserves the child mode from the one that excites its complement? If the ratio is the same in both cases, which additional relation supplies the distinction? A scalar match by itself establishes no such guarantee.

### Where the two accounts separate

In Marr’s $F=E+IB$, the vector part gives $E$ and multiplying the bivector part by $-I$ gives $B$. With his orientation and normalization, all four source-free Maxwell equations survive the change of representation (§11). What selects this particular coupling between the fields?

For Marr, further physical organization differentiates within the electromagnetic projection (FAP, §§10, 12). For R²D the common foundation is enclosing multiplicity. [Addendum 149, §§5–10](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-149-electric-and-magnetic-reads-of-reciprocal-constraint-possibility-propagation.md) derives paired differences for a traveling count pattern. It requires a transverse assignment and calibration for an electromagnetic reading and leaves the full three-dimensional dynamics open.

**We agree on how to decide whether a record is sufficient once the operation is given. Can we derive which operation the enclosing organization actually requires?** The third resonator gives us a place to start.

[Series introduction](https://github.com/r2dscience/r2d-independent-research) · [R²D canon](https://r2dscience.github.io/r2d-canon-publication/) · [Derivations and reproducible checks](https://github.com/r2dscience/r2d-independent-research/blob/main/checks/002-marr.md)

[Print edition](../print/R2D-Evaluation-002-Marr.pdf) · [Python checks](../checks/check_002.py)
