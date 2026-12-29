# OpenAI: What Does a Prime Orbit Count?

*Synthetic arithmetic cohomology and the Birch and Swinnerton-Dyer conjecture*

**Josh E. Baker** · R²D Evaluation 006 · Published December 28, 2026

Start four counters together. One returns to zero every four steps. The other three return every eight, sixteen and twenty-four steps. Whenever any of the last three returns to zero, the first returns with it.

When the first counter reads one, the eight-step counter can read one or five. The sixteen-step counter can read one, five, nine or thirteen. The twenty-four-step counter admits six answers.

**In the prime-orbit calculation below, four paired with eight gives the same answer as four paired with sixteen. Four paired with twenty-four gives zero.**

![Starting on the same four-count reading, eight gives two completions, sixteen gives four, and twenty-four gives six. The refinement to twenty-four admits two different intermediate counts.](assets/openai-orders.png)

### 1. Where the difference enters

Between four and sixteen I can introduce an eight-step count. Between four and twenty-four I can introduce either eight or twelve. Neither of those two readings determines the other. The possible intermediate counts have branched. All three pairs share four distinctions. What changes is the order in which we can refine them.

In Recursively Realized Distinguishability (R²D), the enclosing relation determines which readings can belong to one occurrence. I use the resulting count to predict the answer to a particular calculation in [OpenAI’s first cohomology paper](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L477-L515). It involves three measurements of cohomology length and a sum over the zeros of the Riemann zeta function.

**What does one turn count?** In this correspondence it measures, on a logarithmic scale, how many finer answers stand for the same coarse answer at one elementary step. If that number is $p$, then $k$ successive steps admit $p^k$ answers. The delay grows to $k\ln p$. The weight of the return stays $\ln p$.

I then reverse the comparison. OpenAI gives an example in which a length of $\ln 2$ survives even though every fixed finite reduction misses it. That example puts a precise limit on what I can infer about replacement from the number $\ln 2$.

<!-- page -->

## 2. What makes a replacement elementary?

Each counter reads the same mark $u$. A counter of length $a$ reports $u\bmod a$. In a complete cycle of length $N$ I allow every classification that is unchanged by advancing both marks together. Precisely, advancing them by one must preserve both agreement and disagreement.

Let $d$ be the first positive mark that counts as zero. Advancing both sides gives $u\sim u+d$. If two different remainders below $d$ agreed, their difference would give an earlier return. Hence the classes are exactly the remainders modulo $d$, and $d$ divides $N$. Every divisor works. This is the cyclic enclosure of [Addendum 203, §§2–3](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-203-primes-before-arithmetic-entropy.md#L61-L110).

### What counts as one step?

A finer reading $b$ determines the coarser reading $a$ precisely when $a\mid b$. Write $\pi_{ba}$ for reduction from $b$ to $a$. The R²D multiplicity of a coarse answer $i$ is $W_{a,i}=|\pi_{ba}^{-1}(i)|=b/a$. Each of these $b/a$ possibilities counts as the same one at $a$. For example, the reading $1$ at four admits $1,5,9,13$ at sixteen. At eight it admits $1,5$. Each of those answers carries two possibilities at sixteen.

Let $[a,b]$ denote all admitted intermediate readings, including the ends, ordered by refinement. An interval is a chain if any two of its readings can be ordered from coarser to finer.

**Lemma 006.1.** For $a\mid b$ and $a<b$, the interval is a chain exactly when $b/a=p^k$ for one prime $p$ and $k\ge1$. Every elementary step then admits $p$ continuations per previous answer.

**Proof.** Divide the intermediate counts by $a$. The result is the full set of divisors of $b/a$. The divisors of $p^k$ form one chain. Two distinct prime divisors would be incomparable. Consecutive ratios in the chain equal $p$. $\square$

### Which logarithm belongs to the step?

Give an answer with $m$ compatible realizations the additive reading $\ln m$. A step has size $\ln p$. A chain of $k$ steps has size $k\ln p$. I will need both numbers.

[Addendum 173](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-173-what-is-a-prime-number.md) and [Addendum 203, §5](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-203-primes-before-arithmetic-entropy.md#L144-L185) give a second way to find the step. Let $R_n$ count the distinct simultaneous positions of all counters through $n$.

$$
R_n=\operatorname{lcm}(1,\ldots,n),\qquad
\ln(R_n/R_{n-1})=\Lambda(n).
$$

At $n=p^k$ the new reading contributes one further factor $p$. Otherwise its prime-power readings are already present. This classical identity interprets the von Mangoldt weight as the logarithm of the additional compatible multiplicity. Restrict the permitted classifications and Lemma 006.1 can fail.

<!-- page -->

## 3. What does OpenAI measure?

In the geometry proposed by [Christopher Deninger](https://ems.press/content/book-chapter-files/27103?nt=1), a prime $p$ has a periodic orbit of length $\ln p$. In [Paper I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2476-L2483), the time coordinate can return after one turn while an attached arithmetic label still differs. I begin at the level of the rational numbers, where the label is trivial.

Return number $k$ occurs at $k\ln p$. Its weight is still $\ln p$. R²D distinguishes the multiplicity of the whole chain from that of one step. The same distinction appears when we take the logarithmic derivative of the Euler product,

```math
-\frac{\zeta'(s)}{\zeta(s)}
=\sum_p\sum_{k\ge1}(\ln p)\,p^{-ks}
=\sum_{n\ge2}\Lambda(n)n^{-s},\qquad \Re s>1.
```

### Three length measurements

A profile $h(t)$ prescribes how much vanishing to require along different translates of a diagonal. Use a nonnegative smooth function of compact support. Its two masses and transform are

```math
\mu(h)=\int h(t)\,dt,\qquad \nu(h)=\int e^t h(t)\,dt,\qquad
P_h(s)=\int e^{st}h(t)\,dt.
```

Choose the first pole bound to be $\mu(h)$ so that the first adjusted width is zero. [Paper I’s two-axis theorem](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L477-L515) then gives the first cohomology length

$$
E(h)=\ell H^1_{\mathrm{arith}}(D_h)=\frac12\sum_{\rho}|P_h(\rho)|^2 .
$$

The sum includes multiplicities. There is a separate divisor $D_h$ for each profile. When I change $h$, I adjust the bound with it.

For two disjoint profiles $f$ and $g$, take three lengths, for $f$, $g$ and $f+g$. Form

$$
B(f,g)=\mu(f)\nu(g)+\nu(f)\mu(g)-E(f+g)+E(f)+E(g).
$$

This removes the two individual responses from the joint calculation, with the pole terms included. The [off-diagonal energy identity](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2141-L2189) expresses $B$ as a sum of displacement contributions. At the real place the contribution is

```math
B_\infty(f,g)=\iint \frac{e^t f(t)\,g(t+u)}{1-e^{-2u}}\,dt\,du
\quad\text{when the support of }g\text{ lies strictly to the right of }f.
```

Here $u>0$. The denominator comes from adding the two real-place densities. **The zero in my opening example refers to what remains after subtracting this integral.** Each individual length can be positive.

<!-- page -->

## 4. A test using two counters

Choose integers $1\le a<b$. Let $w$ be a nonzero, nonnegative, smooth window supported in an interval of length $L$. Set

```math
w_a(t)=w(t-\ln a),\quad w_b(t)=w(t-\ln b),
\qquad V=\int e^t w(t)^2\,dt .
```

Choose $L$ so that $L<\ln(b/a)$ and the only possible integer in the open interval $((b/a)e^{-L},(b/a)e^L)$ is $b/a$ itself. If $b/a$ is nonintegral the interval must contain none. Such windows exist. This choice uses the two positions alone.

**Theorem 006.2.** Under the identities of §3 the normalized finite-prime contribution is

$$
\boxed{\displaystyle
C(a,b)=\frac{B(w_a,w_b)-B_\infty(w_a,w_b)}{V}
=\begin{cases}
a\ln p & b/a=p^k,\quad k\ge1,\\
0 & \text{otherwise}.
\end{cases}}
$$

**Proof.** At positive displacement $j\ln p$, Paper I assigns mass $\ln p$. Thus the finite part is

```math
\sum_{p}\sum_{j\ge1}(\ln p)
\int e^t w(t-\ln a)\,w(t+j\ln p-\ln b)\,dt .
```

The support condition excludes every term except a possible $p^j=b/a$. In that term the two windows agree exactly. Substitution of $t=v+\ln a$ gives $aV$. This proves the formula. $\square$

### Reading the answer in both directions

For comparable readings, Lemma 006.1 makes nonzero contact equivalent to a chain of intermediate classifications. Divide the contact by $a$, the number of coarse answers. What remains is the logarithmic size of **one** elementary replacement, however many turns separate the readings.

Conversely, take $a=1$ and repeat the comparison through $N$. One recovers the whole joint count in §2 from the normalized responses,

$$
\sum_{n=2}^{N}C(1,n)=\ln R_N .
$$

Here the windows may narrow as $N$ grows. The result identifies a statistic of the recurrence. It does not recover the individual realizations or prescribe a unique geometry. The displacement identity supplies the analytic input. The R²D argument identifies the precise order relation to which this response is sensitive.

<!-- page -->

## 5. Can I get the answer from the zeros?

I used the same window for five comparisons. On $|x|<1$ take $w(t)=\exp[-4x^2/(1-x^2)]$ with $x=2t/0.15$. Set it to zero elsewhere. The window has width $0.15$. Each of the five ratios passes the separation test in §4.

Instead of summing over prime powers, I calculated the mixed term in the three lengths. Paper I uses the Riemann hypothesis for this step. On the critical line, the translated transform at $\rho=1/2+i\gamma$ is $a^\rho P_w(\rho)$. Combining conjugate zeros gives

$$
E(w_a+w_b)-E(w_a)-E(w_b)
=2\sqrt{ab}\sum_{\gamma>0}|P_w(1/2+i\gamma)|^2\cos(\gamma\ln(b/a)).
$$

The pole contribution is $(a+b)\mu(w)\nu(w)$. I subtracted the mixed term and the real-place integral and divided by $V$. The calculation on this side uses the window, the two positions and the zero ordinates.

![Five comparisons from the four-step count. Spectral estimates from 320 positive ordinates coincide at the displayed precision with the predicted finite-prime responses.](assets/openai-comparison.png)

### Why does the response disappear at twenty-four?

From four to sixteen the separation is $2\ln 2$. One elementary step still contributes $\ln 2$ per coarse answer. [Addendum 205, Theorem 205.1](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-205-recursive-replacement-before-arithmetic-cancellation.md#L37-L67) gives a second way to see why that contribution disappears at twenty-four. Write $n=b/a$ for an integer ratio and $\mu_{\rm M}$ for the Möbius function. Then

```math
\frac{C(a,b)}{a}=\sum_{p\mid n,\ p\ \mathrm{prime}}(\ln p)
\sum_{\substack{d\mid n\\p\nmid d}}\mu_{\rm M}(d).
```

Retain $p$. Each other prime gives a way to pair the squarefree divisors in the inner sum with opposite signs. For $n=4$ only $d=1$ remains. For $n=6$, retaining $p=2$ pairs $1$ with $3$. Retaining $p=3$ pairs $1$ with $2$. Both sums vanish.

With the first 320 positive ordinates the largest absolute difference across these examples was below $2.5\times10^{-10}$. Changing the quadrature from 192 to 256 nodes changed the normalized partial sums by less than $6\times10^{-14}$ in this run.

The sum checks the normalization. Its unseen tail has no certified bound here. The exact result uses §3. The [calculation and recorded results](../checks/006-openai.md) are included with this evaluation.

<!-- page -->

## 6. Why do the two directions weigh differently?

In [Paper I’s displacement measure](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2152-L2177), the total mass at $+k\ln p$ is $\ln p$. At $-k\ln p$ it is $p^{-k}\ln p$. The negative sign is on the displacement. Both masses are positive.

Consider two readings of the same mark, one modulo $p^i$ and one modulo $p^j$, with $i<j$. They have $p^j$ distinct joint realizations. The finest distinction both can recover separately has $p^i$ values. [Addendum 189, §6](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-189-entropy-as-squared-length.md) distinguishes these two counts.

Let $N_i=p^i$ and let $S_{ij}=p^{\min(i,j)}$ count the shared distinctions. Compare the shared count with the number of answers available at the starting end. For $i\ne j$ put

$$
d_{ij}=(\ln p)\frac{S_{ij}}{N_i}.
$$

**Proposition 006.3.** These readings reproduce both directed masses, and

$$
N_i d_{ij}=N_j d_{ji}=(\ln p)S_{ij}=C(p^i,p^j)
\quad (i<j).
$$

**Proof.** For the smaller start $S_{ij}/N_i=1$. For the larger start $S_{ij}/N_j=p^{i-j}$. Multiply by the respective starting counts and apply Theorem 006.2. Conversely, fixing the forward mass and requiring a symmetric weighted comparison forces the reverse mass. $\square$

### Four labels in one orbit

[Paper I’s worked example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2772-L2805) places four labels at $t+i\ln p$, $i=0,1,2,3$, on one unramified orbit. Write $c=e^t\ln p$. The contact of distinct labels is $M_{ij}=cS_{ij}$. The paper sets self-contact to infinity. Its capped comparison of labels 2 and 1 gives, for $j=0,1,2,3$,

```math
\min(M_{21},M_{2j})=c\,(1,p,p,p)_j .
```

At $p=2$, the four charges are $c,2c,2c,2c$. Four unit weights cost $7c$. The $p^{\min(i,j)}$ here is a count. Its logarithm gives the shared entropy of [Theorem 203.4](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-203-primes-before-arithmetic-entropy.md#L111-L143). The distinction matters. For $i<j$, it is $\ln(M_{ij}/c)$ that equals the shared entropy.

### What can I infer from the contact?

[The full comparison is symmetric](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2458-L2461). The two directions refer to different starting multiplicities. Inferring a physical direction of time would require further evidence.

Why do we need marks at all? [Paper I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L125-L135) works with the data a projection from an arithmetic surface would supply, leaving the surface itself unconstructed. [Addendum 187](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-187-even-a-point-requires-an-explanation.md) asks what allows two marks to count as one point. Here the answer can depend on the label carried around the orbit.

<!-- page -->

## 7. Has the mark returned?

Draw a circle and mark a start. Each time the hand completes one turn, exchange two labels, A and B. After one turn the hand is back. After two turns the hand and label are back. Neither observation tells me whether I have completed two turns or four.

This is the problem of [Addendum 225, §2](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-225-what-counts-the-returns.md#L46-L63). A reading retains a tally only if equal readings always give the same count. It is also a precise distinction in OpenAI’s geometry.

### A test where the label matters

At an unramified place let $\phi$ be the arithmetic Frobenius element in the finite Galois group $G$. [Paper I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2476-L2483) identifies

$$
(t,g)\sim(t+\ln p,g\phi).
$$

Thus transporting the label forward gives $g\phi$. Expressing the later mark $g$ back at the original coordinate gives $g\phi^{-1}$. After $k$ turns the original marking agrees exactly when $\phi^k=1$. The period of the marking can exceed the base period.

[OpenAI compares two windows](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2245-L2260) on $(0,L)$ and $(\ln p,\ln p+L)$ with $0<L<\ln p$. Give them unit height and labels $g$ and $g'$. The contribution of the chosen place $w$ is

```math
\frac{\beta_w}{|G|}(\ln p)(e^L-1)\,\mathbf 1_{\{g'=g\phi\}}.
```

Here $\beta_w$ weights that place. Change only the second label. A positive contribution can disappear while both widths and the time separation stay fixed.

**The unmarked count in §4 determines neither the next label nor the number of turns that restores it.** At a ramified place one must compare a whole coset of labels. The accompanying notes show which additional counts the equal-time comparison requires.

### A different return in the Euler factor

In [Paper IV](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L517-L542), put $z=s-1$. The return on sections is $p^{-z}F$, where $F$ realizes crystalline Frobenius. The difference from the identity is $1-p^{-z}F$. The scalar factor follows from the delay. The operator carries additional arithmetic data. It plays a different role from the permutation of labels above.

Even in one dimension, a return acting by $+1$ or $-1$ gives the same base period and two different differences, $1-p^{-z}$ and $1+p^{-z}$. This is a test of sufficiency using two model operators. I make no assignment of these two operators to particular abelian varieties.

<!-- page -->

## 8. Can the two readings be replaced separately?

Take one counter with four positions and another with six. All four positions occur. All six occur. Try to put the second counter at zero while leaving the first at one. A common mark would have to be odd and even.

[Paper I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L2807-L2824) gives a criterion for keeping selected coordinates of a joint reading and setting the others to zero. The result must still have a common realization. This gives me a way to test [Addendum 204, §3](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-204-when-can-the-ones-be-replaced-separately.md#L86-L120). Can each part be replaced while the other retains its identity?

### What is missing from the twenty-four pairs?

Write $C_m=\mathbb Z/m\mathbb Z$, $g=\gcd(a,b)$ and $L=\operatorname{lcm}(a,b)$. Consider the sequence

$$
0\longrightarrow C_L \xrightarrow{\ \pi\ } C_a\oplus C_b
\xrightarrow{\ \delta\ } C_g\longrightarrow 0,
$$

where $\pi(u)=(u\bmod a,u\bmod b)$ and $\delta(x,y)=x-y\bmod g$.

**Proposition 006.4.** This sequence is exact. Keeping the first coordinate and zeroing the second succeeds for every common mark exactly when $g=1$. With equal weight on the common marks it succeeds on a fraction $1/g$.

**Proof.** The first map is injective because only a multiple of $L$ vanishes in both readings. The difference map is onto. Its kernel contains the joint readings and has $ab/g=L$ elements, so it equals their image. For a common mark $u$, the pair $(u\bmod a,0)$ is in the image just when $g\mid u$. Exactly $L/g$ marks pass. $\square$

For four and six there are twelve admitted pairs. The twenty-four candidates fall into two classes according to whether the parities agree. The obstruction has two values. It counts the kinds of discrepancy. It does not count the twelve excluded pairs.

### Carry the comparison into OpenAI’s construction

For a positive rectangle $D$, [Paper II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L225-L264) assigns a finite abelian group $B$ a sheaf $W_D(B)$ of labels formed from partitions of unity, with the common background labels divided out. The assignment is exact in $B$ and its normalized length is $\lambda W_D(B)=\ln|B|$. This also equals the entropy of a uniform draw from $B$. The length requires no sampling assumption. Applying the construction to our sequence gives

```math
\lambda\!\left(\operatorname{coker}W_D(\pi)\right)=\ln g .
```

This is first cohomology of our two-term diagram in degrees zero and one. The equality uses the finite-coefficient construction directly. The complexes for the BSD formula impose many more conditions.

<!-- page -->

## 9. Which comparisons can replace one another?

At four and six the obstruction length is $\ln 2$. At four and eight it is $\ln 4$. At four and twenty-four it is also $\ln 4$. Yet the last two comparisons give different answers in §5.

**The obstruction asks which pairs can occur together. The orbit test asks which elementary return connects the two readings.** Their agreement in one family is strong enough to yield an exact identity.

### A prime chain connects the two measurements

Let $b=ap^k$, $k\ge1$. Then $g=a$ in Proposition 006.4. Write $T$ for the cokernel after applying $W_D$ and $P_{\rm keep}$ for the fraction of successful replacements in the original finite count. By §§4 and 8,

$$
\boxed{\displaystyle
\frac{C(a,b)}{\ln p}=\exp(\lambda T)=\frac1{P_{\rm keep}}=a.}
$$

At $(4,8)$ and $(4,16)$ the normalized contact counts four distinctions, the obstruction has length $\ln4$, and one mark in four permits the independent change. At $(4,24)$ the last two answers persist but the orbit response is zero. A shared count alone loses the order of its refinements.

### A second limit, even on one chain

Suppose each refinement doubles the count. At level $j$ compare a cyclic counter $C_{2^j}$ with a record of $j$ binary marks. In the second model the only receiving maps I designate are truncations to the first $i$ marks. In the first model use reductions modulo $2^i$.

Record the binary digits of a cyclic position in order from least significant to most significant. This gives a bijection at each level commuting with every designated projection. Both models preserve every fiber count, every shared count and every unmarked response assigned to this tower by §6.

Now require addition of a record to itself. Modulo four the outputs are $0$ and $2$. With two binary marks added component by component modulo two, the only output is $00$. The image lengths in Paper II’s normalization are $\ln2$ and zero.

This example gives a converse test. The bijections cannot also preserve addition. The full cyclic recurrence of §2 supplies extra structure. I cannot infer it from the tower of counts. [Addendum 186](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md) requires the representation to preserve the next operation when that operation is part of the enclosing comparison.

<!-- page -->

## 10. Where did the two alternatives go?

At four and six I can point to the two parities. I know which operation separates them. OpenAI gives a much harder example of the same numerical length.

### An obstruction of length $\ln 2$

On the ordinary integers the map $x\mapsto2x$ misses the odd integers. Its cokernel is $C_2$. Reduction modulo two detects the failure immediately.

In [Paper II](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L590-L604) the authors consider $2-U$ on a synthetic reference lattice. The operator $U$ is a limit of shifts. Their map is invertible in every local realization and modulo every positive integer. Still, its cokernel has counting length

```math
\int_0^1\ln|2-e^{2\pi i t}|\,dt=\ln2.
```

The mean follows by writing the integrand as $\ln2+\operatorname{Re}\ln(1-e^{2\pi it}/2)$. Every nonconstant Fourier term integrates to zero. The paper supplies the substantive step identifying this mean with cokernel length.

The cokernel is uniquely divisible. Multiplication by each positive integer is a bijection on it. In particular its quotient by twice itself is zero. The same operation leaves the whole parity discrepancy in §8. These two lengths share the numerical value $\ln2$ under the stated normalizations and give opposite answers to a doubling test.

### Follow the count through the finite stages

In the [finite models behind this example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L5235-L5274), take $n=2^j$. The defect is a summand of rank $1/n$ modulo $2^n$. I model its length by a cyclic block of weight $1/n$. Its whole length is $\ln2$. At depth $r$, reducing the block modulo $2^r$ resolves a length

$$
L_n(r)=\frac{\min(r,n)}{n}\ln2 .
$$

For any fixed $r$ this goes to zero. For $r=n$ it is always $\ln2$. Thus

$$
\lim_{r\to\infty}\lim_{j\to\infty} L_{2^j}(r)=0,\qquad
\lim_{j\to\infty}\lim_{r\to\infty} L_{2^j}(r)=\ln2 .
$$

The local determinants still record the volume change. It is the finite reductions that lose the discrepancy. **A logarithmic length does not by itself identify the alternatives, the allowed replacements or the resolution at which a difference remains visible.** Paper II’s [more general construction](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L5018-L5031) permits any nonnegative real length.

<!-- page -->

## 11. How much resolution must be retained?

For the example just given, retaining half the length at stage $n$ requires depth at least $n/2$. A fixed probe eventually misses almost everything. Can I tell when a family of finite counts avoids this loss?

At stage $j$ take finitely many cyclic blocks of orders $p^k$, all for the same prime. Let $w_{j,k}\ge0$ be their total weights at depth $k$. In units of $\ln p$, the full length and the length visible modulo $p^r$ are

$$
T_j=\sum_{k\ge1} k w_{j,k},\qquad
V_j(r)=\sum_{k\ge1}\min(k,r)w_{j,k}.
$$

This is the shared-digit count of [Addendum 189](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-189-entropy-as-squared-length.md) with weights. Unlike a single unweighted finite count, a block here can carry a fraction of one unit.

![At every stage the total remains one. A fixed depth sees progressively less. Following the stage at half its depth retains one half.](assets/openai-depth.png)

**Theorem 006.5.** Suppose $T_j\to T<\infty$ and $V_j(r)\to V(r)$ at every fixed positive integer depth. Then

$$
T-\lim_{r\to\infty}V(r)
=\lim_{r\to\infty}\lim_{j\to\infty}\sum_{k>r}(k-r)w_{j,k}.
$$

The left side vanishes exactly when $\lim_{r\to\infty}\sup_j\sum_{k>r}k w_{j,k}=0$.

**Proof.** Write $D_j(r)=T_j-V_j(r)$. Subtracting the two finite sums gives the identity. The stated uniform bound suffices since $D_j(r)\le\sum_{k>r}k w_{j,k}$. Conversely, if the loss vanishes, choose $r$ with $T-V(r)$ arbitrarily small. For all sufficiently late stages $D_j(r)$ is then small. Increase $r$ to cover the finitely many earlier stages. This cannot increase any $D_j$. Now $\sum_{k>2r}k w_{j,k}\le2D_j(r)$ for every $j$. $\square$

This is the uniform integrability condition in a finite counting model. It decides exactly when all fixed-depth limits together recover the total. It makes no assumption that every synthetic object is a sum of such blocks.

<!-- page -->

## 12. Can one comparison settle every stage?

In the finite family of §11, let a single positive integer $m$ act by multiplication on every block. Write $r$ for the exponent of $p$ in $m$. On $C_{p^k}$ the image has $p^{\max(k-r,0)}$ elements. Thus the weighted logarithmic size of the images, in units of $\ln p$, is exactly $D_j(r)$.

**Corollary 006.6.** The fixed-depth readings recover the limiting length if and only if, for each $\epsilon>0$, one positive integer $m$ makes this image size smaller than $\epsilon$ simultaneously at every stage.

**Proof.** An integer with exponent $r$ gives the same image sizes as $p^r$. The proof of Theorem 006.5 gives precisely $\lim_{r\to\infty}\sup_jD_j(r)=0$ when recovery holds. Conversely a common $m$ bounds $T_j-V_j(r)$ at every stage. Take the limit in $j$ and then let the tolerance decrease. $\square$

In §10 each stage separately admits a choice with zero residual. For any fixed $m$, the residual at stage $n$ tends to one. This is the distinction between a suitable choice for each stage and one choice suitable for every stage.

[Paper II’s condition on families of maps](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3551-L3571) also asks for one denominator across the indices covered by its accuracy bound. Its condition additionally controls growth and real size. My corollary identifies the shared quantifier in an elementary model. It does not replace those estimates.

### What settles the question for the paper’s objects?

The [product formula with defect](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3180-L3200) supplies a different, decisive test. In its rationalized category take a degree-zero map $F$ with lattice source, invertible in a local realization. Under the theorem’s hypotheses it is injective, and

$$
\sum_v d_v(F)=\ell(\operatorname{coker}F)\ge0 .
$$

The left side adds changes of logarithmic volume at all places using common integral models. It vanishes exactly when $F$ has the required arithmetic inverse. For $2-U$, every finite place contributes zero. The real place contributes $\ln2$. Local invertibility and preservation of volume are separate readings.

For a complex the formula uses alternating signs. [Paper II gives an example](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-II-Comparison-to-Galois-cohomology-December-25-2026/build/main.tex#L3300-L3311) of equal positive lengths in adjacent degrees. Their difference is zero and both survive. This explains why concentrating the measurement in a single degree, as in the three measurements of §3, matters to the interpretation of a zero.

<!-- page -->

## 13. What does the BSD comparison require?

The Birch and Swinnerton-Dyer conjecture relates the behavior of an $L$-function near $s=1$ to arithmetic data of an abelian variety. Write the first nonzero term as $c(s-1)^r$. The conjecture specifies the exponent and the coefficient. The second question demands a more exact comparison.

[Paper IV](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L164-L205) gives a useful example. Omitting the Euler factor at a good prime $p$ for an elliptic curve over the rationals preserves the order $r$ but multiplies $c$ by $`\#E(\mathbb F_p)/p`$. A reading sufficient for the rank can fail for the coefficient.

### Why one map must work everywhere

The authors compare local expansions with those supplied by a single global section. They read the resulting determinants analytically through the Euler product and arithmetically through periods, heights and lattice indices. Relative comparisons leave a normalization to determine. The issue is whether all the local coordinate changes arise from one arithmetic isomorphism.

[Addendum 176](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/addenda/addendum-176-what-must-agree-across-all-primes.md#L198-L212) asks a related question in a different model. Can one integral change of basis serve all the prime comparisons? The integer $945$ leaves remainder one modulo $2,4,8$ and zero modulo $3,5,7,9$. Continue the rule to all prime powers. The Chinese remainder theorem settles any finite list of these requirements. A single integer satisfying the infinite list would be divisible by every odd prime, forcing zero, which fails at two. The domain of allowed answers matters.

[Paper IV goes further](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-IV-L-functions-of-abelian-varieties-December-25-2026/build/main.tex#L1789-L1835). A map realizing the inverse coordinates locally could still have a cokernel of positive length. The authors construct the arithmetic identification in both directions. The product formula then removes the remaining discrepancy in the modulus. The [final BSD paper](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L193-L212) addresses positivity on the real approach separately.

### A comparison to take back to OpenAI

I would put the Lie-coordinate map beside $2-U$ and ask what distinguishes them after every local test of invertibility has passed. The answer is quantitative. In the first case the common inverse forces the total change of logarithmic volume to vanish. In the second it is $\ln2$. In a degree-zero comparison of the specified kind, that one additional reading settles the question.

**Four to sixteen and four to twenty-four settle the first question.** Both have four shared answers. Only the first can be traversed by repeating one kind of elementary replacement. The orbit calculation detects precisely that difference.

The comparison also runs the other way. R²D assigns $\ln 2$ to two equally available alternatives. OpenAI exhibits the same length where no finite reduction can recover such a pair. Before I say what a length counts, I have to show which distinction I can carry into the next operation and how I can recover it.

<!-- page -->

## 14. What was published when?

**R²D canon history through December 28, 2026.** All times are Pacific. Each linked commit records when a text or change entered the repository. Manuscript dates and rendered editions can differ.

### The canon and its addenda

**September 14 and 25.** The [integrated PDF](https://github.com/r2dscience/r2d-canon-publication/blob/17064b4f76b66fe071e57e1c5eee00b9caa9525d/index.qmd) is the archival baseline. Parts I–IV carry the September 25 scientific revision. Their [editable Markdown sources](https://github.com/r2dscience/r2d-canon-publication/commit/17064b4f76b66fe071e57e1c5eee00b9caa9525d) became authoritative on **October 7**.

**October 9–21.** [The first 74 addenda](https://github.com/r2dscience/r2d-canon-publication/commit/134861da422fe4ae0c8652136a47d8c3b1343efb) entered the book list on October 9. [Review status changed for 55](https://github.com/r2dscience/r2d-canon-publication/commit/6c0059d32f3b1918f2d7fbdbc854e3d11477db6e) on October 10. On October 21 the [edition note](https://github.com/r2dscience/r2d-canon-publication/blob/72686eeca9436aee3eff86025896bd7a8114b9a5/index.qmd) explicitly included the addenda, with [83 listed through 106](https://github.com/r2dscience/r2d-canon-publication/commit/72686eeca9436aee3eff86025896bd7a8114b9a5). The numbers have gaps.

**October 24 – December 9.** The canon added [107–113](https://github.com/r2dscience/r2d-canon-publication/commit/cd2eff735f86b34ba0f683b4686ae0bc5e1485b5), [115–120](https://github.com/r2dscience/r2d-canon-publication/commit/76c71d75fb04c7308e34fee7652d715fc6a7eedb), [121](https://github.com/r2dscience/r2d-canon-publication/commit/dd5bc91d11bc82b122ed748ee13d129176f52ba5), [122–155](https://github.com/r2dscience/r2d-canon-publication/commit/67f3a2e0bc12b1d779030ef8e19fa6bae6339417) and [156–163](https://github.com/r2dscience/r2d-canon-publication/commit/4c37e699c9a7dc89bf5e18ec4a2b12b381c37785), then reached [166](https://github.com/r2dscience/r2d-canon-publication/commit/546aaaba8a2786d5e13eea13a01a085c98dce4a1). The manuscript first numbered 114 entered as 121.

### The counting argument in this evaluation

**December 14–20.** [173](https://github.com/r2dscience/r2d-canon-publication/commit/68b7e29fad43606d4a1d4062a2d6a7e637ca0363) gave the joint recurrence count on December 14. The [introduction](https://github.com/r2dscience/r2d-canon-publication/commit/d8ae43cb1305ce15c228f9e366b2c6876906895d) entered that evening. [176](https://github.com/r2dscience/r2d-canon-publication/commit/3b180052933290d2cde6974b707b1733358f9494) addressed one basis across primes on December 17. [Both addenda were revised](https://github.com/r2dscience/r2d-canon-publication/commit/a985f8878564c86e8160c541f5bbbe050d8eded7) on December 19. The [verification guide](https://github.com/r2dscience/r2d-canon-publication/commit/004a5e1850df15b269670061e75c57cbb5a0cc89) followed on December 20.

**December 22–23.** [183](https://github.com/r2dscience/r2d-canon-publication/commit/00a5d4e830dc37843c54e54f4a0f6042968e45aa) compared counting and spectral values. [185](https://github.com/r2dscience/r2d-canon-publication/commit/118ac47473a68f15a601425143bc9e12744a8823), [186](https://github.com/r2dscience/r2d-canon-publication/commit/6a874445ebd17496c005a0b792bb7b5ec8691a95), [187](https://github.com/r2dscience/r2d-canon-publication/commit/0bdd4d4ff3ae8d0e880a8ca4313214e2af97189b) and [188](https://github.com/r2dscience/r2d-canon-publication/commit/d3078e5906707b2bb10b4a0d6af3ad7ef8b71dab) addressed resolution, continuation, points and identification. [189](https://github.com/r2dscience/r2d-canon-publication/commit/4bdb0b7178979da668046a3e97c8db4196429492) related shared digits to length on December 23.

**December 24.** The [Lean companion](https://github.com/r2dscience/r2d-lean/commit/e45f4a8569352da3dd0da1a4b65b87e53bb7b656) entered at 1:50:19 pm. [203](https://github.com/r2dscience/r2d-canon-publication/commit/1aad16e3eeff70f75a90b52d1ad4b57d0ad0155a) entered at 1:50:43 pm. Its [original Theorems 203.3–5](https://github.com/r2dscience/r2d-canon-publication/blob/1aad16e3eeff70f75a90b52d1ad4b57d0ad0155a/addenda/addendum-203-primes-before-arithmetic-entropy.md#L87-L185) already give prime steps, shared counts and the increment $\Lambda(n)$. [205](https://github.com/r2dscience/r2d-canon-publication/commit/92e90582f8bada5e8f1bafa8837f517f22fb49b1) supplied signed cancellation at 3:21:43 pm. [204](https://github.com/r2dscience/r2d-canon-publication/commit/fd47610a9cfb1a26987623295425841fa3b174db), dated December 24, was revised and committed **December 25**. The same commit corrected references in 205.

**December 27–28.** [217](https://github.com/r2dscience/r2d-canon-publication/commit/1d556bf1090229d5492b0bef31074975de822e5b) gave a standard for agreement. [220–226](https://github.com/r2dscience/r2d-canon-publication/commit/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d) followed at 6:12 am December 28, including the test for counting returns in 225. The [book list](https://github.com/r2dscience/r2d-canon-publication/blob/dfef32f5a0e8778f0b5b8cd9172479c09a8da19d/_quarto.yml) now includes 202 addenda.

### The independent mathematical record

[Deninger](https://ems.press/content/book-chapter-files/27103?nt=1) proposed prime orbits in 1998 and [developed the Frobenius comparison](https://arxiv.org/abs/2301.11643v1) in 2023. [OpenAI’s December 19 paper](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/build/main.tex#L495-L515) already uses prime-power windows. OpenAI’s [December 25 collection](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/history.md#december-25-2026) includes Papers I–IV and the full BSD claim. The [merge](https://github.com/openai/math/pull/11) occurred December 26 at 11:10 pm, December 27 at 07:10 UTC.

**December 28 · Evaluation 006.** This evaluation presents the comparison in §§2–13 and the numerical tests. I treat the [manuscripts](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/README.md) as preprints. This chronology establishes neither priority nor independent verification of the full BSD argument.

[Series introduction and editorial policy](../README.md) · [Sources, exact dates and reproducible checks](../checks/006-openai.md) · [R²D canon history](../history/README.md) · [Print edition](../print/R2D-Evaluation-006-OpenAI.pdf)
