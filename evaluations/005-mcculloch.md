# What does a horizon remove?

*Mike McCulloch on quantised inertia and the rotation of galaxies*

**Josh E. Baker** · Evaluation 005 · December 27, 2026

I have three switches. You can see two of them. You see the first one on and the second one off. I have covered the third.

In one arrangement I can move the third switch while you watch the other two. In another, the number of switches that are on must always be even. You know that the third switch is on.

I covered exactly the same length of the panel both times. I can even arrange for you to see every possible pair of settings equally often in both experiments.

**How much choice remains hidden behind the cover? One bit in the first experiment. None in the second.**

## 1. What McCulloch puts at the boundary

Mike McCulloch proposes that the inertia of a body depends on how far its surroundings extend in two directions. In the direction of acceleration he keeps a cosmic horizon. In the opposite direction he places a nearer Rindler horizon. In his radiation account the two horizons suppress Unruh radiation differently, producing a reaction against acceleration.

In [his August 30 reply to critics](https://physicsfromtheedge.blogspot.com/2026/), McCulloch points to two further arguments. Comparing horizon widths and counting bits give him the same fractional correction to inertia. I can recover the fraction before assigning a length to anything. I can also say exactly when each place that disappears from view costs a full binary choice.

In Recursively Realized Distinguishability (R²D), the enclosing relation determines which alternatives can replace one another. All the switch settings compatible with my two visible marks count as **One** answer. The multiplicity of that answer is two in the first arrangement and one in the second. The difference lies in what the whole panel permits. A horizon can hide a mark while the enclosing relation still fixes its value.

### The comparison goes both ways

A conventional gravitational calculation can assign a galaxy’s extra orbital acceleration to additional source mass. McCulloch assigns it to reduced inertia. R²D also allows a change of gravitational calibration. Each geometry has equal standing as a projection. I give all three descriptions the same orbit. Each can preserve the measured acceleration exactly.

**Give them a second orbit and a single fixed R²D calibration can fail.** McCulloch’s formula tells me precisely how much the calibration would have to change. Following the formula back to his horizon reveals a change in which acceleration he counts. At one radius that choice can change the predicted speed by 7.46%.

<!-- page -->

## 2. Two horizons, one fraction

McCulloch and Giné take the cosmic diameter to be $\Theta$. Write $R=\Theta/2$. For the acceleration magnitude $A$ used to set the nearer horizon, they take $d=c^2/A$. I use a capital $A$ to keep this acceleration distinct from the orbital reading below. Define

$$
q=\frac{c^2}{R}=\frac{2c^2}{\Theta},\qquad
\mu=\frac{m_i}{m}=1-\frac{q}{A}=1-\frac{d}{R}.
$$

Here $m$ is the unmodified mass and $m_i$ the proposed inertial response coefficient. I consider $0<d\le R$. At equality the formula gives zero. The orbit comparisons require a positive mean response.

### What survives the change in geometry?

In [the horizon-width paper, equations 5–12](https://www.m-hikari.com/astp/astp2020/astp1-4-2020/p/gineASTP1-4-2020.pdf#page=4), the two uncertainties in position are represented by half-circumferences. The relative difference in inverse widths is

$$
\frac{1/(\pi d)-1/(\pi R)}{1/(\pi d)}=1-\frac dR.
$$

In [McCulloch’s corrected manuscript, equations 5–9](https://www.researchgate.net/publication/345459726_Quantised_Inertia_and_Galaxy_Rotation_from_Information_Theory), he counts Planck lengths. Write $N=R/\ell_P$ and $K=d/\ell_P$. After his normalization, the fraction is $(N-K)/N$. Both the common factor $\pi$ in the first comparison and the chosen unit of length in the second disappear.

### An R²D construction before length

Let the enclosure admit $N$ ordered places. A complete possibility names a place $j$ and one of its $w_j>0$ compatible realizations. An enclosing comparison distinguishes only whether the place lies beyond a cut after $K$. All complete possibilities with the same answer can replace one another for this purpose. Count each once.

**Proposition 005.1.** The fraction beyond the cut equals $1-K/N$ at every cut exactly when all places have equal multiplicity.

**Proof.** Write $W=\sum_j w_j$ and $F_K=\sum_{j>K}w_j/W$. Then $F_{K-1}-F_K=w_K/W$. The proposed fractions give $1/N$ for every difference. Equal multiplicities also suffice by summation. $\square$

This gives a finite realization of the full family of fractions. For rational $d/R$ choose the corresponding integers. Other ratios follow by a limit. The physical identifications $K/N=d/R$ and $\mu=F_K$ are additional.

Now admit all $N^2$ ordered pairs of places. Shorten the first list to $K$ and keep the second intact. The missing fraction is still $1-K/N$. Shorten both lists and it becomes $1-(K/N)^2$. For $N=4$ and $K=2$, eight of sixteen pairs disappear in the first comparison and twelve in the second. **Even in an area representation the linear fraction survives when only one of the two comparisons changes.**

<!-- page -->

## 3. When does a place count as a bit?

One possible place among $N$ and one binary choice at each of $N$ places are different enclosures. McCulloch’s information argument gives us a reason to compare them.

Let $\Omega$ be the set of complete binary records of length $N$ admitted by the enclosure. Retain the first $K$ marks. For any visible record $y$ let $W_K(y)$ count its compatible completions. This is the [R²D multiplicity](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-i.md) of one readable result.

```math
W_K(y)=|\{x\in\Omega:\pi_K(x)=y\}|\le 2^{N-K}.
```

**Proposition 005.2.** Every visible record leaves exactly $N-K$ independent binary choices available precisely when every admitted visible record can be joined to every binary suffix.

**Proof.** There are just $2^{N-K}$ possible suffixes. Each can complete a given prefix at most once. Equality for each prefix therefore means
$`\Omega=\pi_K(\Omega)\times\{0,1\}^{N-K}`$. The converse follows by counting. $\square$

![Every visible pair has two completions on the unrestricted panel. The even panel keeps exactly one of those completions per pair.](assets/mcculloch-panel.png)

For the full set of binary records, $\log_2 W_K(y)/\log_2|\Omega|=(N-K)/N$. This recovers the fraction in §2 by counting the choices hidden within a single answer.

With all eight settings admitted, $\log_2 W_2(y)=1$ for every pair. Under the even rule, $\log_2 W_2(y)=0$. With uniform weights each pair has probability $1/4$ on both panels. Even changing which switch I cover leaves these statements true. [Addendum 170, §2](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-170-what-a-readability-horizon-conceals.md) gives the same test at eight places.

### What comes back when I lift the cover?

On the unrestricted panel I can leave the hidden switch alone or reset it to zero. Neither action changes the visible pair. On uncovering it, the first procedure restores the original reading every time. The second does so half the time for uniform preparations. Recovering a place and recovering its former value are different tests.

McCulloch’s §3 describes recovery on deceleration. To recover the original value after a reset, something else must have retained the distinction. In a [symmetric memory reset](https://www.nature.com/articles/nature10872), the usual isothermal minimum for an unbiased bit without side information is $k_BT\ln 2$. His equation 2 uses $k_BT\log_2 2$. Keeping his separate $mc^2=k_BT$ calibration in equations 7–9, the usual minimum would multiply $m_i/m$ by $\ln 2$. That factor cancels only if the reference energy is scaled with it. **The fraction alone cannot establish a reset, heat release or mechanical response.**

<!-- page -->

## 4. What can one orbit tell us?

Give three investigators the same radius $r$, circular speed $v$ and baryonic mass model. For this comparison use a spherical weak-field description, with reference calibration $G_0$ and enclosed baryonic mass $M_b$. Write

$$
g=\frac{v^2}{r},\qquad b=\frac{G_0M_b}{r^2},\qquad D=\frac{g}{b}>1.
$$

The common reading is the ratio of orbital acceleration to the acceleration calculated from the baryonic model. I hold the radius and baryonic model fixed when I change representations.

The first investigator keeps $G_0$ and infers a source $M_{\rm dyn}$. McCulloch keeps the baryonic source and writes $\mu g=b$. The third keeps that source and changes the gravitational calibration to $G_n$. Dividing each equation by $b$ gives

$$
D=\frac{M_{\rm dyn}}{M_b}=\frac1{\mu}=\frac{G_n}{G_0}.
$$

Each number determines the other two. The orbit leaves unresolved which physical attribution to make. That applies equally to the inferred source, the inferred inertial response and the inferred calibration.

### The condition McCulloch places on R²D

In [Part IV, §§10.34–36](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iv.md) and [Addendum 110, §§2 and 6](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-110-the-inferred-gravitational-source-is-not-an-occupied-object.md), take matched background cycles with frequency ratio $\rho=f_n^\Phi/f_0^\Phi$. Assume that $G h(f^\Phi)^2/c^5$ is invariant across the two backgrounds with $h,c$ fixed. The corresponding gravitational area comparison gives

$$
\frac{\mathcal A_{\rm eff}}{\mathcal A}=\rho^2=\frac1D=\mu=1-\frac{d}{R}.
$$

**The fraction of horizon distance lost in McCulloch’s account equals the fraction of gravitational area retained in this R²D representation.** The two sides compare different physical quantities. Equating their numerical values preserves the orbital response. It gives no reason to identify the two surfaces.

[Part IV, §3.22](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iv.md#322-inertia-is-persistence-of-the-enclosing-motion-classification) treats inertial persistence as the preservation of a background-relative motion classification. Here we are asking how large a response accompanies a change. The persistence statement alone cannot supply that magnitude.

For one orbit I could always define $\rho$ from $D$. A theory that assigns several orbits to the same gravitational background has made a stronger commitment. It has to keep the same calibration when I move to the next orbit.

<!-- page -->

## 5. Which acceleration sets the horizon?

In [*Galaxy rotations from quantised inertia and visible matter only*, equations 4–6](https://link.springer.com/article/10.1007/s10509-017-3128-6), McCulloch adds a variable contribution from inhomogeneities to the slowly varying rotational acceleration. Call its magnitude $u$. Follow his scalar sum $A=g+u$. At the galactic edge he takes $u=q$. His balance and its consequence are

$$
g\left(1-\frac{q}{g+u}\right)=b,\qquad
u=q\quad\Longrightarrow\quad g^2=b(g+q). \tag{1}
$$

Between equations 6 and 7, McCulloch explicitly replaces the orbital acceleration on the right by the baryonic estimate $b$. His published rotation curve, used again in his [October 2026 discussion of lensing](https://physicsfromtheedge.blogspot.com/2026/10/quantised-inertia-galactic-lensing.html), is

$$
g^2=b(b+q). \tag{2}
$$

One can take (2) as a separate prescription. Requiring both (1) and (2) to hold exactly for the same positive $g,b,q$ would require $b(g-b)=0$. But the whole discrepancy we set out to explain is $g>b$.

### What would make the replacement exact?

**Theorem 005.3.** For $g>b>0$ and $q>0$, the force balance with $A=g+u$ produces the published curve exactly when $u=b+q$.

**Proof.** The balance fixes $g+u=qg/(g-b)$. Using $bq=(g-b)(g+b)$ from (2) gives

$$
g+u=\frac{g(g+b)}{b}=g+b+q.
$$

Conversely, insert $u=b+q$ into the balance to get $g(g+b)=b(g+b+q)$. Cancel $bg$ on both sides. $\square$

### One example with whole numbers

Measure all accelerations in a unit for which $q=40$. Take $b=9$. With the stated residual of 40, equation (1) gives $g=24$. The published curve gives $g=21$.

Try to keep 21 and the original residual. The horizon gives a fraction $1-40/61=21/61$. The orbit needs $9/21=3/7$. Change the residual to 49 and the horizon gives $1-40/70=3/7$ exactly.

**The published curve can be preserved. In this comparison doing so requires the residual to carry the baryonic acceleration as well as the cosmic scale.** That is a physical condition one can take back to the distribution of matter in the galaxy.

<!-- page -->

## 6. What if the residual fluctuates?

McCulloch calls the extra acceleration variable. A single number in the formula might stand for many realizations of the same orbit. In [the R²D continuation test](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md), the next operation decides what that number must preserve.

Hold $g$ fixed. Count each complete record once, so each residual $u$ has weight proportional to its multiplicity. Write angle brackets for the mean. I introduce the following rule for averaging the response.

$$
b=g\left(1-q\left\langle\frac{1}{g+u}\right\rangle\right).
$$

The horizon distance is proportional to the reciprocal acceleration. Replacing all residuals by their arithmetic mean before calculating the horizon can change the result.

**Theorem 005.4.** For a proposed orbit on the published curve, the average above gives the required response exactly when the harmonic mean of $g+u$ is $g+b+q$. In that case

$$
\langle u\rangle-(b+q)
=\left\langle\frac{(u-b-q)^2}{g+u}\right\rangle\ge0.
$$

**Proof.** The balance gives $\langle1/(g+u)\rangle=(g-b)/(qg)$. By §5 the reciprocal of this number is $H=g+b+q$. Expand $(g+u-H)^2/(g+u)$ and average. The result is $\langle g+u\rangle-2H+H^2/H$, as claimed. Reversing the first substitution establishes sufficiency. $\square$

### Five ways to realize one response

Return to $g=21$, $b=9$, $q=40$. Suppose three realizations give $u=42$ and two give $u=63$. The five horizons give

$$
\left\langle\frac{1}{g+u}\right\rangle
=\frac35\frac1{63}+\frac25\frac1{84}=\frac1{70}.
$$

The five residuals average 50.4. A single residual of 49 gives the same response, $3/7$.

No distribution with mean $q$ can supply the required response at fixed $g$. A lower bound on acceleration by itself specifies no mean.

### Can the five count as One again?

Add one more realization with $u=63$. It contributes $g\mu=11$. Combining it with the five gives $(5\times9+11)/6=28/3$. Combining it with one copy of the effective residual gives $(9+11)/2=10$.

**The effective residual can replace the five for the first comparison. To carry the answer into the next count it must also carry their multiplicity.** Giving it weight five restores the answer for every further addition under this rule. It preserves both the sum and the count.

<!-- page -->

## 7. What if the orbit fluctuates too?

I have required each realization to carry the same orbital acceleration. Let me relax that requirement and restore McCulloch’s original $u=q$ in every realization. This gives a second way to recover his curve and a lower bound on the fluctuations it requires.

Write $X$ for a nonnegative orbital acceleration in one realization. I now require only that the two averages be

$$
g=\langle X\rangle,\qquad
b=\left\langle X\left(1-\frac{q}{X+q}\right)\right\rangle
=\left\langle\frac{X^2}{X+q}\right\rangle .
$$

At fixed radius the first average would use $\langle v^2\rangle/r$. The square of a mean speed would be a different measurement. The second average allows the force balance to hold for the ensemble. It does not impose the same $b$ separately on each member.

**Proposition 005.5.** Suppose $g^2=b(b+q)$ with $g>b>0$. If every admitted $X$ lies between zero and $M$, these two averages require $M\ge g+b$. The bound is sharp.

**Proof.** Since $X^2/(X+q)=X-qX/(X+q)$, the required mean is

$$
\left\langle\frac{X}{X+q}\right\rangle
=\frac{g-b}{q}=\frac{b}{g+b}.
$$

On the other hand $X/(X+q)\ge X/(M+q)$. Averaging gives $b/(g+b)\ge g/(M+q)$. Use $g^2/b=b+q$ to obtain $M\ge g+b$. Equality permits only $X=0$ and $X=M$. Give the upper value weight $g/(g+b)$ and the lower value the rest. Both required means follow. $\square$

### Ten realizations of the same two numbers

Take seven realizations with $X=30$ and three with $X=0$. At $q=40$,

```math
\langle X\rangle=\frac7{10}\,30=21,\qquad
\left\langle\frac{X^2}{X+q}\right\rangle=\frac7{10}\frac{900}{70}=9.
```

The zero refers to the orbital part alone. The full horizon acceleration there is $q$. This example admits the zero-response endpoint. It is a count of possible records, with no assertion that a star follows this history.

**The discrepancy in §5 survives small fluctuations.** With $u=q$, any distribution reproducing these two means must reach at least 30. More generally an independent upper bound below $g+b$ would rule out this entire explanation, whatever the multiplicities.

<!-- page -->

## 8. Where do the predictions separate most?

The balance with $u=q$ and the published curve both give $g\sim\sqrt{bq}$ at small $b/q$. For an exterior orbit with fixed enclosed baryonic mass this gives $v^4\sim G_0M_bq$. Both approach $g/b=1$ at large $b/q$. The common flat-speed limit and the common high-acceleration limit leave the intervening prediction unresolved.

Write $g_1$ for the positive solution of (1) with $u=q$ and $g_2$ for the published curve. At the same $b,q$,

$$
g_1=\frac{b+\sqrt{b^2+4bq}}{2},\qquad
g_2=\sqrt{b(b+q)}.
$$

![The predicted speed ratio peaks at 1.0746 when the baryonic acceleration divided by the cosmic acceleration is one half. The ratio approaches one at either end.](assets/mcculloch-speeds.png)

**Proposition 005.6.** At fixed radius the largest ratio of the predicted speeds is $(4/3)^{1/4}$, attained exactly at $b=q/2$.

**Proof.** Set $y=g_1/b>1$. Then $q/b=y(y-1)$, so

$$
\left(\frac{g_2}{g_1}\right)^2
=\frac{1+y(y-1)}{y^2}
=\frac34+\left(\frac1y-\frac12\right)^2 .
$$

The minimum occurs at $y=2$. There $g_1=q$ and $`g_2=\sqrt3\,q/2`$. Since $v^2=rg$, the larger predicted speed exceeds the smaller by **7.46%**. $\square$

McCulloch uses $\Theta=8.8\times10^{26}\ \mathrm m$ for the present cosmic diameter in his 2017 paper. The largest fractional speed difference then occurs at $`b\simeq1.02\times10^{-10}\ \mathrm{m\,s^{-2}}`$. A useful galaxy must also place this acceleration within the region where the proposed residual prescription applies.

<!-- page -->

## 9. Two rings of one galaxy

Select two circular orbits with different positive baryonic accelerations $b_1,b_2$ in the domain of the same prescription. Keep the cosmic scale, the reference calibration and the method for assigning baryonic mass fixed.

Under [Part IV, §10.75](https://github.com/r2dscience/r2d-canon-publication/blob/main/canon/part-iv.md#1075-what-is-constant-is-the-dimensionless-gravitational-count-calibration), peers sharing one gravitational background have one $G_n$. If the entire discrepancy is assigned to that common calibration in §4, both orbits must give the same $D$. McCulloch’s published curve instead requires

$$
D(b)=\sqrt{1+q/b},\qquad \rho(b)=(1+q/b)^{-1/4}.
$$

**No single fixed calibration can represent both orbits.** The first function is strictly decreasing. For example, $b_1=q$ and $b_2=q/4$ give $D_1=\sqrt2$ and $D_2=\sqrt5$. At fixed enclosed baryonic mass those radii differ by a factor of two.

A variable calibration could reproduce the curve. R²D would then have to identify the two backgrounds and supply their recurrence ratio independently. A source model would have to supply its mass profile. The inertia model has to supply the acceleration that sets its horizon. The orbit is the common test of all three assignments.

### A calculation to do together

Each pair $(b,g)$ gives two estimates of the same cosmic acceleration.

$$
q_1=\frac{g^2}{b}-g,\qquad q_2=\frac{g^2}{b}-b.
$$

The original fixed residual requires $q_1$ to equal the stipulated $q$ across the selected rings. The published curve requires $q_2$ to do so. Their difference is $q_2-q_1=g-b$. If neither fits, both prescriptions need work in that domain. If the uncertainties admit both, the comparison remains open.

I would use [resolved rotation curves](https://arxiv.org/abs/1609.05917), compute $b$ from the baryonic field with the actual disk geometry, and compare speeds near the maximum in §8. Distance, inclination and stellar mass-to-light ratio must be treated [jointly across each galaxy](https://arxiv.org/abs/1803.00022). The spherical source translation in §4 has a narrower domain. These are proposed tests. I have not fitted galaxy data or calculated photon deflection.

**McCulloch has given R²D a quantitative condition to meet.** If his curve holds, I can tell him which recurrence ratio it requires at each orbit. In return, the same calculation tells him what his horizon must count. With a fixed orbital reading, the required effective residual exceeds the cosmic scale by exactly the baryonic acceleration. That extra term is where I would look for the physics of the enclosure.

[Series introduction](../README.md) · [McCulloch’s 2017 derivation, pp. 3–4](https://arxiv.org/pdf/1709.04918#page=3) · [Sources and reproducible checks](../checks/005-mcculloch.md) · [Print edition](../print/R2D-Evaluation-005-McCulloch.pdf)

