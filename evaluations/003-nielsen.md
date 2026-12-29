# Which phase does a detector lose?

*Jenny Lorraine Nielsen on the Hopf fibration, gauge fields and measurement*

**Josh E. Baker** · Evaluation 003 · December 27, 2026

Imagine two hands on a clock with no numbers. Turn both hands together by a quarter turn. The second hand stays just as far ahead of the first. Now turn the second hand alone. A record of the two lengths misses both changes. A record of how far the second hand leads misses only the first.

Which record did the detector keep?

Jenny Lorraine Nielsen’s work gives this question a precise geometry. The circle above a point of the Hopf sphere contains every common rotation of two marks. Where both marks are present, we can still read an angle on the sphere. It tells us how far one mark lies ahead of the other.

**The Hopf projection preserves the very distinction that a measurement of the two shares alone loses.** The opportunity I see in Nielsen’s work is to follow that distinction into a second measurement.

## 1. Where the two approaches meet

I first took up Nielsen’s choice of a single turn in [Addendum 195, §5](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-195-what-does-the-hopf-fibration-count.md). [Addendum 197, §13](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-197-what-counts-as-one-event.md) takes up her question about the possible orders of events. Her work has already shaped two questions I ask in Recursively Realized Distinguishability (R²D). What counts as a complete turn? What counts as one event?

Nielsen starts with a field that includes the reference for comparing phases. R²D starts with the enclosing relation that determines which replacements preserve a reading. **Nielsen’s Hopf geometry and the conventional geometries of quantum states and gauge fields have equal standing in R²D.** All geometries, including those I use here, are projections of the same underlying counting structure. Multiplicity comes first.

Nielsen’s map and the R²D count group the same possibilities together. **That agreement leaves the detector rule open.** I propose two ways to average phase. They agree on every measurement of either system alone. For the product preparation in §10, the same joint outcome has probability $2/9$ under one rule and $1/9$ under the other.

**Scope.** I examine the arguments for the Hopf geometry, projection and readout, with a separate comparison of time order. The sources and versions are listed in §12. Both averaging rules and the joint test are my proposals. Nielsen’s particle mass calculations lie outside its scope.

<!-- page -->

## 2. The same map from two questions

I place two marks $a,b$ on a clock with $K$ positions. With an external reference there are $K^2$ ordered pairs. Cover the reference and keep every relative comparison. The delay $d=b-a$ modulo $K$ survives. Each of its $K$ values has exactly $K$ extensions $(a,a+d)$. The enclosing comparison counts each delay once. Replacing both marks by a common shift preserves that count. Successive shifts add modulo $K$.

With $s$ occupied roles, all joint assignments allowed and every pairwise delay readable, the first row of the delay table fixes the rest. There are $K^{s-1}$ internal readings and $K$ extensions of each. This is [Theorem 195.1](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-195-what-does-the-hopf-fibration-count.md).

### Give the two marks a share

Join successive marks into circles and allow every share $0\le t\le1$. These are the representation choices in §195.4. Write the phases in radians. A role of zero share has no mark.

```math
z_0=\sqrt{1-t}\,e^{ia},\qquad z_1=\sqrt{t}\,e^{ib}.
```

Varying the shares and dropping the absent mark at each endpoint gives the unit sphere in $\mathbb C^2$. With the external reference covered, (195.7) gives

$$
H_R(z)=\big(2\overline z_0z_1,\ |z_0|^2-|z_1|^2\big)=(X+iY,Z).
$$

Nielsen’s [*Helmholtz to Hopf Fibration*, §5, p. 9, (10)](https://philarchive.org/archive/NIEFHT#page=9) gives

$$
H_N(z)=\big(2z_0\overline z_1,\ |z_0|^2-|z_1|^2\big)=(X-iY,Z).
$$

**Correspondence.** The maps agree after reversing the orientation of one coordinate. They permit exactly the same replacements.

**Proof.** The height fixes the shares. Off the poles, the complex entry fixes the relative phase. Thus two representatives of one point differ by a common phase. At a pole the sole occupied mark supplies the entire circle. The conventional rank-one projector $zz^\dagger$ contains the same data. Its diagonal gives the shares and its off-diagonal gives Nielsen’s complex entry divided by two. Each description recovers the others. $\square$

Nielsen makes the circle of extensions visible. The projector lets me compute any rank-one comparison. The count tells me what question I gave up when I covered the reference.

Nielsen emphasizes the role of complex numbers on pp. 9–10. In real coordinates the same comparison uses a dot product for $X/2$ and an oriented determinant for $Y/2$. Multiplication by $i$ is a quarter turn. What survives the change of notation is the ability to distinguish the two senses of rotation.

<!-- page -->

## 3. Does freedom of gauge require a twist?

Nielsen identifies a real ambiguity in reconstructing a potential from a magnetic field. In [*Helmholtz to Hopf Fibration*, §3, Theorem 1, pp. 5–6](https://philarchive.org/archive/NIEFHT#page=6), she asks whether that ambiguity forces a nontrivial bundle. Her proof turns on the difference between being able to choose a single reference everywhere and having the field uniquely choose it for us.

### A potential we can write everywhere

Take the product bundle $\mathbb R^3\times U(1)$. The constant phase $1$ gives a global section. In real potential units, with $r^2=x^2+y^2+z^2$, take

```math
A=xe^{-r^2}\,dy,\qquad A'=A+d\chi
```

for any smooth compactly supported $\chi$. The curvature at the origin is $dx\wedge dy$, so the field is nonzero. Yet $dA'=dA$ for every choice. Both potentials are global and decay at infinity. Changing the section changes the representative.

The field leaves an entire class of potentials available on a trivial bundle. A global section selects one representative of a given connection. It gives no physical preference to that section. If “ineliminable” already requires that a global section be impossible, this obstruction has to be established independently.

### Where Nielsen’s geometry supplies the missing distinction

On every closed sphere the example above has $\int_{S^2}dA=0$ by Stokes’ theorem. For the curvature Nielsen writes on p. 10, with her orientation and imaginary units,

```math
F=\frac{i}{2}\sin\theta\,d\theta\wedge d\phi,\qquad
\frac{1}{2\pi i}\int_{S^2}F=1 .
```

This calculation rules out a single global potential on that sphere. The integral measures one turn between local references. I would put it at the center of the argument.

**The same local freedom occurs in both constructions. The comparison over the whole sphere separates them.** If we begin with electromagnetic data, which enclosing comparison fixes that integral? The next two sections give different ways to answer.

<!-- page -->

## 4. Why one turn?

Over the equator let the local reference change by $T(d)$ turns when the internal delay is $d$ turns. If changes compose by addition and one continuous rule works at all resolutions, then $T(d)=kd$ modulo one for an integer $k$. Indeed, the lift to real turns fixing zero is additive by continuity, and one complete turn must have integer image.

Here the actual change of label is required to retain differences. The topological degree by itself specifies no such measuring procedure.

### A finite test of Nielsen’s choice

**Proposition 003.1.** In this additive family the following requirements select the same two orientations.

1. The change of label distinguishes all delays on every finite cyclic clock.
2. Pulling the bundle back by maps from the sphere to itself can realize every integer Chern number.
3. $|k|=1$.

**Proof.** A clock with $K$ marks gives $K/\gcd(K,k)$ different answers. For $k=0$ they coincide. For $|k|>1$ the $|k|$-mark clock loses them all. Either unit sign permutes every clock. This is [Theorem 195.3](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-195-what-does-the-hopf-fibration-count.md). On the sphere, a map of degree $j$ multiplies the integrated Chern number by $j$. Maps of every integer degree exist, for example by suspending circle maps of degree $j$. The obtainable numbers form $k\mathbb Z$, which contains one exactly for the two unit signs. $\square$

### What the universal construction adds

Nielsen asks a more extensive question in her unified field manuscript (§2.2, Theorem 7). Require pullback to give a natural bijection from homotopy classes of maps into the proposed base to circle bundles up to isomorphism for every admitted space. Take the test spaces to include both the proposed base and $\mathbb{CP}^{\infty}$, for example in the setting of CW complexes. Her base then has the homotopy type of $\mathbb{CP}^{\infty}$. One direction classifies her bundle. Her premise supplies the reverse map for the universal bundle. Injectivity makes both composites homotopic to the respective identities.

R²D’s (195.19) gives $S^{2s-1}\to\mathbb{CP}^{s-1}$ when all shares of $s$ roles are admitted. The sphere calculation tests the first nontrivial level. Passing it leaves open which families nature must admit and which connection they carry. That is the physical content I would seek for Nielsen’s completeness requirement.

<!-- page -->

## 5. Can a detector count a whole turn?

Take Nielsen’s sphere and label a latitude by the fraction of area in its northern cap, $x=(1-\cos\theta)/2$. Her curvature gives a cap integral of $x$ turns. Every connection below gives the same half turn at the equator.

$$
f_k(x)=x+(k-1)x(2x-1),\qquad k\in\mathbb Z.
$$

Use $`A_N=i f_k\,d\phi`$ and $`A_S=i(f_k-k)\,d\phi`$ on the northern and southern charts. The respective coefficients vanish quadratically in polar distance at their own poles. The forms are regular there. They differ by $`ik\,d\phi`$ and have common curvature $`i f'_k(x)\,dx\wedge d\phi`$. The normalized integral over the sphere is $f_k(1)-f_k(0)=k$.

![Three cap integrals agree at the equator and end at zero, one and two turns.](assets/nielsen-caps.png)

**Proposition 003.2.** Without a bound on the variation of the curvature, any finite set $S$ of interior cap readings of Nielsen’s connection is compatible with every integer total. Replace $f_k$ by

$$
f_{k,S}(x)=x+(k-1)x\prod_{s\in S}\frac{x-s}{1-s}.
$$

The same endpoint and chart calculation works. At every sampled $s$ the second term vanishes. These are comparison connections. They need not satisfy the same field equations or rotation symmetry.

**A way to recover the count.** Suppose $|f'|\le L$ independently. Include both poles and take steps of size at most $h$ with $Lh<1/2$. Each change is then the unique difference of the observed phases in $(-1/2,1/2)$ turns. Their sum gives $k$. With bounded phase errors $\epsilon$ in turns, $Lh+2\epsilon<1/2$ suffices if the endpoints are fixed. The choice of resolution now has an explicit physical meaning.

<!-- page -->

## 6. A second projection occurs at the detector

In her unified field manuscript, §9.7, Theorem 69, Nielsen connects measurement with a loss of phase at a real observation. Remark 44 and the parallel [version 5, §6.2, Theorem 52 and Remark 24](https://www.preprints.org/manuscript/202604.0315/v5) present this as a physical interpretation. They leave the dynamics of a particular detector open. I would give the two projections different names.

The first sends a normalized vector $z$ to its ray $[z]$. It forgets a common phase. For the second, fix an orthonormal detector basis with $n+1$ distinguishable channels and record the shares

$$
\mu([z])=(|z_0|^2,\ldots,|z_n|^2)\in\Delta^n,\qquad \sum_j |z_j|^2=1.
$$

Here $\Delta^n$ is the simplex of possible lists of shares. This is the usual projective moment map in these units. It is my proposed precise reading of the phase-insensitive report. For two channels it keeps only the height $Z$, giving $((1+Z)/2,(1-Z)/2)$.

**Proposition 003.3.** For a fixed list with $m$ positive shares, each ray above it has a circle of normalized representatives. The fiber of $\mu$ is a torus of dimension $m-1$. The number of supported outcomes for this detector is $m$.

**Proof.** Give every occupied role a phase. Quotient by their one common phase, or set one occupied mark to zero. This leaves precisely $m-1$ free angles. An absent role has no angle. On the $K$-clock the corresponding counts are $K^m$ marked vectors, $K^{m-1}$ rays and one list of shares. Each ray has $K$ marked representatives. This is the support-dependent form of [Theorem 195.1](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-195-what-does-the-hopf-fibration-count.md). $\square$

### Why the target matters

Nielsen describes a map onto $\mathbb{RP}^n$ with an $n$-torus over every real point. The interior torus count works for $\mu$. At a single occupied channel the fiber of $\mu$ is a point. Already for two channels the range is an interval, whereas $\mathbb{RP}^1$ is a circle.

The two real rays $[1:1]$ and $[1:-1]$ illustrate the difficulty. A rule fixing all real rays must keep them separate. The shares coincide. There is a further obstacle if the proposed projection is continuous and fixes the real slice. The real circle inside $\mathbb{CP}^1$ bounds a hemisphere. Projecting the hemisphere onto that circle while fixing its rim would contract a loop of winding one inside the circle. This is impossible.

A useful alternative takes the nonnegative square roots of the shares. It selects one chamber of the real space and states exactly which distinctions the detector gives up. Each input now gives one list of weights. Selecting one occurrence from that list is a further question.

<!-- page -->

## 7. Two readings agree. Can a third separate them?

[Addendum 204, §7](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-204-when-can-the-ones-be-replaced-separately.md) supplies a six-count test. Start with $a=2$ and choose $b=1+i$ or $1-i$. Make three comparisons of the same pair.

$$
\begin{aligned}
Z&=(|a|^2,|b|^2),\\
X&=(|a+b|^2,|a-b|^2)/2,\\
Y&=(|a-ib|^2,|a+ib|^2)/2.
\end{aligned}
$$

Both preparations give $Z=(4,2)$ and $X=(5,1)$. The third gives $(5,1)$ for one and $(1,5)$ for the other. Normalizing by six gives the corresponding channel weights. This comparison uses fresh preparations. A destructive first read could remove the distinction before the second setting is used.

The first two questions agree even though the relative phase differs. The third reads the sign of the missing coordinate. Nielsen’s orientation in §2 interchanges the labels of this last pair if the detector convention is also reflected.

### How much did the count determine?

Theorem 204.4 goes further under stated hypotheses. Reversible marks form a Hausdorff topological group. The continuous, nonnegative count $M$ has compact sublevel sets and vanishes exactly at the identity. Each other mark has a direction $n$ on the sphere that varies continuously. At two nonparallel unit references $u$, the counts $M(1\pm n\cdot u)/2$ of (204.13) pass the separate replacement test of Theorem 204.2. Under these conditions even one distinction beyond both reports forces the full Hopf representation up to orientation. The six-count example exhibits the distinction. It cannot establish every hypothesis about a physical detector.

### What turns a geometric weight into a frequency?

For unit vectors the Fubini–Study convention $d=\arccos|\langle k,z\rangle|$ gives $\cos^2d=|\langle k,z\rangle|^2$. Nielsen brings that identity into view. A measured frequency requires a rule assigning weight to the detector’s alternatives. For example, normalizing the fourth powers instead would change the first report from $(2/3,1/3)$ to $(4/5,1/5)$ while preserving its phase equivalences.

That alternative only tests what follows from the equivalences. [Addendum 73, §§27–41](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-073-normalized-realization-occurs-before-the-born-rule.md) supplies additional measure conditions in dimension at least three. [Addendum 99, §§8–9](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-099-born-rule-consistency-without-primitive-quantum-causation.md) distinguishes a calibrated response from an underlying count. The same demand for a physical calibration applies to R²D.

<!-- page -->

## 8. Which phases are averaged together?

Nielsen’s Theorem 36 organizes fields by integer winding along a circle. In Theorem 69 (iii) her detector selects a matching winding sector by Fourier orthogonality. Part (v) assigns phase averaging to the macroscopic detector. A joint interaction brings these two claims together. Does a detector that selects one total winding retain the relationships within that sector?

[Addendum 209, Theorems 209.9–10](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-209-recursive-orbital-replacement-and-the-hopf-fibration.md) helps isolate the issue. An orbital label forgets a whole common circle. Adding the squares of both marks leaves just a common sign. A single ordinary return reverses the two finer marks together. Theorem 209.14 admits independent sign choices on $n$ records. When their comparison graph has $c$ connected components, there are $2^{n-c}$ reports with $2^c$ presentations per report. Joining two components makes one relative sign readable again. The reusable result here is the rule for sharing a reference. The physical interpretation of the marks changes between the two problems.

### Three changes of reference

Assume that three modes with labels $j=0,1,2$ can be prepared and read as distinct channels. Consider two labelled systems prepared identically in one run. Write $c_j$ for each complex amplitude. Compare three actions.

- **Common phase.** Multiply every $c_j$ by $e^{i\alpha}$. The ray is unchanged.
- **One winding reference, W.** Multiply $c_j$ by $e^{ij\theta}$, with one uniformly distributed angle shared by both systems.
- **Independent channel phases, D.** Multiply $c_j$ by $e^{i\theta_j}$ with independent uniform angles across channels. Use the same three angles for both systems in the run.

W and D are two candidate averaging rules I introduce. Each retains all channel populations. Each also removes every off-diagonal entry of a single-system density matrix. For W the multiplier of entry $j,k$ averages to

```math
\frac1{2\pi}\int_0^{2\pi}e^{i(j-k)\theta}\,d\theta=\delta_{jk}.
```

For D the two independent factors average to zero when $j\ne k$. Thus **every measurement on one system alone agrees**, provided the random setting remains unavailable.

A joint detector can ask another question. In W, the phase accumulated by the ordered pair $(0,2)$ is exactly the phase accumulated by $(1,1)$. In D those phases need not agree. This is the distinction to look for in the next operation.

<!-- page -->

## 9. Four entries that survive only together

For a pair of labelled systems, write $ij$ for the ordered state $|i\rangle\otimes|j\rangle$. A matrix entry between $ij$ and $kl$ survives W exactly when $i+j=k+l$. It survives D exactly when the two lists contain each label equally often. These tests follow by integrating the corresponding exponentials, as in §8.

![Nine by nine matrix. Fifteen entries survive both averages. Four more connect 02 or 20 with 11 under the shared winding rule.](assets/nielsen-entries.png)

**Proposition 003.4.** For $m$ consecutive integer labels, the numbers of ordered matrix entries retained by W and D are

$$
N_W=\frac{2m^3+m}{3},\qquad N_D=2m^2-m,\qquad
N_W-N_D=4\binom m3 .
$$

**Proof.** Classes of equal sum have sizes $1,2,\ldots,m-1,m,m-1,\ldots,1$. A class of size $r$ contributes $r^2$ ordered entries. Summing gives $N_W$. For D there are $m$ equal-label classes of size one and $\binom m2$ classes of size two. This gives $N_D$ and the difference. $\square$

For three modes the totals are 19 and 15. These are entries the averaging rule allows to survive. An input can still give zero in any particular entry. The four extra entries are two conjugate pairs.

Consider the enclosing reading “total winding two.” Its multiplicity is three. The ordered realizations are $02$, $11$ and $20$. A detector that also records how many times each label occurs replaces that one class by two, of sizes two and one. The count of possible ordered comparisons falls from $3^2$ to $2^2+1^2$. This single division accounts for all four entries.

The distinction has a direct expression in detector language. Let $P$ project onto the full winding-two class and let $Q$ project onto $11$. Set $R=P-Q$. For an input density matrix $\rho$, a coherent selection gives $P\rho P$. Resolving which subclass occurred and discarding that extra report gives $Q\rho Q+R\rho R$. The two traces agree for every input. Only the first output retains the terms $Q\rho R+R\rho Q$.

The ordinary density matrix makes the surviving entries easy to calculate. Nielsen’s winding labels explain why their sums agree. R²D asks which substitutions the joint apparatus actually admits. This is the question of joint participation in [Addendum 214, §§14–16](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-214-what-must-occur-together.md).

<!-- page -->

## 10. How many systems must share the reference?

Use two labelled systems, each initially in the state

$$
|\psi\rangle=\frac{|0\rangle+|1\rangle+|2\rangle}{\sqrt3}.
$$

Apply one shared draw of W or D. Test the two orthogonal outputs $|\pm\rangle=(|02\rangle\pm|11\rangle)/\sqrt2$ and retain all other events as a third outcome. Each selected input string has amplitude of magnitude $1/3$. For phases $\phi_j$ after the draw, the two probabilities are

$$
P_\pm=\frac{1\pm\cos\Phi}{9},\qquad
\Phi=\phi_0+\phi_2-2\phi_1 .
$$

In W the two accumulated phases coincide. In D the cosine averages to zero. **The unconditional predictions for $(+,-,\text{other})$ are $(2,0,7)/9$ and $(1,1,7)/9$.** Conditional on either $+$ or $-$, the plus fractions are $1$ and $1/2$, respectively. Randomizing the two systems separately removes this contrast.

### The first possible disagreement

**Theorem 003.5.** For three distinct integer windings $a<b<c$ with the two uniform rules of §8, the least number of labelled systems sharing one draw for which some joint test can distinguish the averages is

$$
r_*=\frac{c-a}{\gcd(b-a,c-b)} .
$$

**Proof.** Let $p=(b-a)/g$, $q=(c-b)/g$, where $g$ is the denominator above. Compare two strings of length $r$. Their difference in label counts $d$ satisfies $\sum d_j=0$. Equal total winding further requires $a d_a+b d_b+c d_c=0$. Since $p,q$ are coprime, the solutions are integer multiples of $(q,-p-q,p)$. D keeps just the zero difference.

Any nonzero multiple requires at least $p+q$ places on each side. At equality compare $q$ copies of $a$ followed by $p$ of $c$ with $p+q$ copies of $b$. The equal-amplitude preparation and the plus and minus test above work with these strings. Thus no smaller joint state can separate the averages, and this one does. $\square$

Changing the third winding from 2 to 3 while keeping 0 and 1 moves the first difference from two systems to three. The detector must permit the coherent comparison within an equal-total-winding sector. The theorem grants that operation.

<!-- page -->

## 11. A second check with three flashes

Nielsen’s [*Why Euclidean General Relativity Is Superior*](https://philarchive.org/archive/NIEWEG#page=1) asks us to consider the family of possible temporal orders together. [Addendum 197, §13](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-197-what-counts-as-one-event.md) already took up this question for simultaneous flashes. I now allow one flash to occur earlier in the original frame.

Let $\tau=ct$. Along one spatial axis, compare a Euclidean projection onto a tilted unit vector with the time component of a Lorentz boost. I give both the same range $|\beta|<1$ and the same marked time axis.

$$
T_E=\frac{\tau-\beta x}{\sqrt{1+\beta^2}},\qquad
T_L=\frac{\tau-\beta x}{\sqrt{1-\beta^2}} .
$$

Every ordering and tie agrees because the numerators agree and each denominator is a common positive factor. Consider three flashes in $(\tau,x)$ coordinates,

$$
A=(0,0),\qquad B=(1,2),\qquad C=(1,-2).
$$

Their scores are $0,1-2\beta,1+2\beta$. As $\beta$ increases, the strict orders are $CAB$, $ACB$, $ABC$ and $BAC$, with ties at $-1/2,0,1/2$. Every pair can reverse. Yet $A$ cannot be last since the other scores sum to two. Restricting the Euclidean tilts to $|\beta|<1/2$ leaves only the two middle orders.

**Four orders survive a change of geometry. The clock readings do not.** At $\beta=3/5$ a unit interval at fixed $x$ reads $5/\sqrt{34}$ in the Euclidean comparison and $5/4$ in the Lorentzian one. My tilted clock and its allowed range are explicit choices for this flat comparison.

### What selects the range?

In Nielsen’s §2.3, (8), $\operatorname{diag}(-\sigma,1,1,1)$ has determinant $-\sigma$. At zero it has rank three, whereas her Euclidean metric in (3) has rank four. Any continuous real path connecting those two signatures must encounter degeneracy. The interpolation as written cannot establish equivalence of the metric theories.

The order comparison gives a constructive question in its place. Which enclosing relation selects the allowed tilts and the clock normalization? Matching all orders would still leave the normalization open.

<!-- page -->

## 12. What I would ask Nielsen to calculate

The strongest agreement is exact. In her two-component construction and in R²D the very same replacements define a point of the Hopf sphere. Her geometry puts the change of reference in view. The counting description distinguishes three things a detector could retain separately. It can retain a common rotation against another reference, a relative phase between channels, or only the shares.

My first question for Nielsen is about the coupling in her measurement proposal.

**When two systems encounter the same detector reference, does the interaction preserve the comparison between $02$ and $11$?**

Both alternatives carry total winding two. A detector sensitive to each occupation separately can still erase their relative phase. I would ask for the allowed preparation, the joint interaction and the readout operator. If superpositions of different total windings are forbidden but coherent comparisons within a sector are allowed, prepare the balanced pair $(|02\rangle+|11\rangle)/\sqrt2$. Both terms stay within total winding two. The plus probabilities are then $1$ under W and $1/2$ under D.

For this balanced input, let $\gamma$ be the mean of $e^{i\Phi}$. An ideal analyzer with adjustable phase $\delta$ gives $P_+(\delta)=(1+\operatorname{Re}(e^{-i\delta}\gamma))/2$. Calibrate the analyzer on the same input without the phase averaging. Unit contrast then supports W over D. Zero contrast supports D over W. Intermediate contrast calls for a different average or an additional loss of coherence.

If the comparison is forbidden, the restriction itself tells us something about the apparatus beyond the Hopf map. The numerical alternatives here are my proposed test. Which outcome follows from Nielsen’s apparatus remains open.

### Texts and scope

J. L. Nielsen, [*Helmholtz to Hopf Fibration*](https://philarchive.org/archive/NIEFHT#page=1), working notes (2026), §§3–5, pp. 5–10. Jennifer Lorraine Nielsen, [*Why Euclidean General Relativity Is Superior*](https://philarchive.org/archive/NIEWEG#page=1), November 4, 2025, §§1–4.

Jennifer Lorraine Nielsen, [*A Complete and Unified Gauge Theory with Gravity on the Complex Hopf Fibration*](https://philpapers.org/archive/NIETTU.pdf#page=1), dated August 14, 2026, Theorems 7, 36 and [69](https://philpapers.org/archive/NIETTU.pdf#page=159), Remark 44. The [archive](https://philarchive.org/versions/NIETTU) lists revisions through November 26, 2026. I have not assessed those later versions. For a dated parallel text see [*The Complex Hopf Fibration as the Canonical Space for Gauge–Gravity Unification*, v5](https://www.preprints.org/manuscript/202604.0315/v5), July 17, 2026, Theorems 2, 19 and 52, Remark 24. This evaluation addresses these arguments in the identified texts.

For conventional phase averaging see Bartlett, Rudolph and Spekkens, [*Reference frames, superselection rules, and quantum information*](https://arxiv.org/pdf/quant-ph/0610030#page=5), (2.8)–(2.10). Numbered 003 results are calculations in this evaluation.

[Series introduction](https://github.com/r2dscience/r2d-independent-research) · [R²D canon](https://r2dscience.github.io/r2d-canon-publication/)

[Print edition](../print/R2D-Evaluation-003-Nielsen.pdf) · [Reproducible checks](../checks/check_003.py) · [Scope and instructions](../checks/003-nielsen.md)
