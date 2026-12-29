# Can a clock remember the calculation?

*Luke Hutchison on reversible computation, the arrow of time and orbital capture*

**Josh E. Baker** · Evaluation 004 · December 27, 2026

I give you a clock with five positions, numbered zero through four. Each step of the clock carries out one instruction. Your job is to tell me whether the instructions came in the order AABB or BBAA.

I have chosen the instructions so that both orders restore the original state. I will even let you repeat the experiment and check the clock position at any time you like. You get exactly the same distribution of readings for both orders.

Now compare two positions of the clock with one another.

Halfway through the transfer, the blank qubits can give you a reference. I toss a fair coin before each run, independently of the program. Heads, I prepare all the blank qubits as zeros. Tails, I prepare them all as ones. I use the same apparatus throughout.

**On one trial with equally likely orders, your best chance is one half if I keep the toss secret. If I tell you how the coin landed, it rises to five in eight.** The preparations are the same in both comparisons. The record tells you which order the clock reading favors.

## 1. What Hutchison made possible

In [Paper VI, §III.B](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L313-L372), Luke Hutchison gives a single clock rotation that serves every circuit of a specified length. He shows exactly where the instructions enter the construction and why they disappear from a reading of clock position. In [§IV.C](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L542-L550) he asks how much of the order of two operations survives in their result. I want to bring these two arguments together.

[Addendum 180, §§6–7](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-180-computation-and-recursive-replacement.md) already took up Hutchison’s work. In Recursively Realized Distinguishability (R²D), the enclosing comparison determines which histories can replace one another. Information is the name we give to what we can read of that replacement.

Hutchison’s quaternionic geometry, the conventional complex matrices I use below and the geometries used in R²D have equal standing. **All are projections of the same underlying counting structure.** The quaternion product makes a reversal of order easy to see. The clock makes it possible to ask where that distinction is still readable.

**Scope.** I follow computation, erasure and capture through the December 26, 2026 version of *Octonionic reality*. I specify two clock arrangements and propose an experiment to compare them. The five-in-eight result is an ideal calculation for one trial with equal prior odds. The calculation uses ordinary associative matrices and leaves Hutchison’s exceptional qutrit proposal open.

<!-- page -->

## 2. Six histories, one return

Hutchison considers arrangements of $m$ operations of each of two kinds. I take his two quaternionic axes perpendicular and his parameters $\alpha=\beta=\pi/2$ in [§IV.C, (28)](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L544-L549). In the complex two-dimensional representation, using the Pauli matrices,

$$
A=-i\sigma_x,\qquad B=-i\sigma_y,\qquad C=AB=-i\sigma_z.
$$

These are half turns of the measured spin direction. The relations $A^2=B^2=-I$ and $BA=-AB$ are the multiplication rules I need. I fix these particular phases when I put the gates on the clock.

Read a word from left to right in time. The first letter acts first. With two of each letter there are six complete histories. The ordered product acts on a spinor as follows.

$$
\begin{aligned}
+I &\quad AABB,\ ABBA,\ BAAB,\ BBAA,\\
-I &\quad ABAB,\ BABA.
\end{aligned}
$$

For example, two adjacent B’s give $-I$. The two A’s surrounding them contribute a second minus sign. In ABAB the product is $(BA)^2=-I$.

### Where did the sign go?

A spinor and its negative give the same spin direction. The Hopf reading $`q\,n\,\bar q`$ is unchanged when $q$ is replaced by $-q$. A coherent reference arm that bypasses the operations can recover the sign by interference. Its relative phase must be fixed. A measurement of the final spin alone permits all six orders to replace one another.

Let $X_m$ contain the $\binom{2m}{m}$ words with equal numbers of the two letters. Count each word once. Let $\pi$ specify the complete report an apparatus is allowed to keep. The R²D multiplicity of report $y$ is

```math
W_y=|\{w\in X_m:\pi(w)=y\}|.
```

At $m=2$ the spin report has one class of size six. The referenced sign gives classes of sizes four and two. [Addendum 195, §4](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-195-what-does-the-hopf-fibration-count.md) identifies the common phase removed by the Hopf reading. [Addendum 209, §§14–15](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-209-recursive-orbital-replacement-and-the-hopf-fibration.md) asks what becomes readable once there is another occurrence to compare with it.

I will now use two positions of a single clock as the two occurrences. Each run starts at zero. The comparison uses coherent alternatives within that run.

<!-- page -->

## 3. One rotation serves many calculations

Let $K$ be the number of steps. A step from clock site $k-1$ to site $k$ applies a unitary $V_k$ to the data. The reverse step applies its inverse. Write $U_0=I$ and $U_k=V_k\cdots V_1$. Hutchison chooses the forward coupling

$$
J_k=\frac{\hbar\omega}{2}\sqrt{k(K+1-k)} .
$$

In the clock sector with one excitation, use clock first in the tensor product. The Hamiltonian consists of the terms $J_k|k\rangle\langle k-1|\otimes V_k$, their adjoints and a constant $-\hbar\omega K/2$ times the identity.

### Where Hutchison puts the program

Change coordinates by $D=\sum_k |k\rangle\langle k|\otimes U_k$. Each forward step of $D^\dagger H D$ contains $U_k^\dagger V_k U_{k-1}=I$. The remaining matrix generates a rotation for spin $K/2$. The constant fixes the phase at arrival.

For a clock starting at zero and data initially in $|\psi\rangle$, the state at time $t$ is

```math
\sum_{k=0}^{K} a_k |k\rangle\otimes U_k|\psi\rangle,\qquad
a_k=e^{iK\omega t/2}(-i)^k\sqrt{\binom Kk}
\,x^{k/2}(1-x)^{(K-k)/2},
```

where $x=\sin^2(\omega t/2)$ and $0\le t\le t_*=\pi/\omega$. One way to see the coefficients is to rotate $K$ identical two-state factors. Exactly $\binom Kk$ strings have $k$ factors in the second state. Their normalized symmetric sum gives site $k$.

At arrival, $a_K=1$. At every time the probability of site $k$ is $p_k=|a_k|^2$. The program disappears because every $U_k$ preserves norm.

**A count that helps and a count that misleads.** At $K=4$ the five site weights halfway through are $(1,4,6,4,1)/16$. The six in the middle counts equal contributions to one clock position in the symmetric representation. The six in §2 counts different programs. I can change the set of programs and leave every clock weight unchanged.

Hutchison identifies computation with the associative flow of physical time. I draw a different conclusion in [Addendum 180, §7](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-180-computation-and-recursive-replacement.md). The common rotation supplies the timing. The association between clock positions and operations resides in $D$. The same rotation can carry a different order of instructions.

**R²D gives the enclosing operation causal priority.** It determines which completed steps can replace one another in the next operation. Computation is our reading of those successive replacements. I can test that distinction by holding the rotation and the completed calculation fixed.

<!-- page -->

## 4. What the clock can read on its own

A clock can be read in a basis that compares two sites coherently. Trace out the data, initially in state $\rho$. The clock density matrix $R$ has entries

```math
R_{\ell j}=a_\ell\overline{a_j}\,
\operatorname{tr}(\rho\,U_j^\dagger U_\ell).
```

This is the weighted form of the operator overlap measurement in [Boette and Rossignoli, §III.4, (76)–(79)](https://arxiv.org/html/1806.00956v2). I assume a fixed site phase convention and access to both real and imaginary parts. All $a_j$ are nonzero at an interior time. Repetitions at that time can therefore recover the whole overlap table.

### A spin that stays in place

Each $V_k$ is the letter $G_k$ acting on one qubit. Start it unpolarized, $\rho=I/2$. Keep only the clock. For $0\le j\le K-2$ define

$$
g_j=\frac{R_{j+2,j}}{a_{j+2}\overline{a_j}}
=\frac12\operatorname{tr}(G_{j+2}G_{j+1}).
$$

The preceding operations drop out by cyclicity of the trace. Two equal letters give $-1$. Different letters give zero. The corresponding comparison between adjacent sites gives zero for either letter because both gates have trace zero.

**Theorem 004.1.** For words of length $K\ge1$, the complete fixed-spin clock gives exactly the word up to exchanging A and B everywhere.

**Proof.** Pick the first letter. The equal or different answers then specify each successive letter. There are only two choices. Conversely, conjugating all operations by $(\sigma_x+\sigma_y)/\sqrt2$ exchanges A and B. This preserves the initial state and every trace in $R$. Even an arbitrary measurement on the clock gives the same statistics for both choices. $\square$

At four steps, AABB and BBAA both give *same, different, same*. No more precise clock measurement within this arrangement can supply the missing first letter.

A clock class here means equality of the full probability law for every admitted measurement. Identifying that law generally takes many preparations. [Theorem 185.5](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.md) requires the comparison to include every reference that actually survives.

<!-- page -->

## 5. When is a second reading useful?

The clock groups a word with its letter exchange. A reference arm reads the final sign. Which questions can both answer independently? Which can we answer only by keeping the two reports together?

For $m$ letters of each kind, fix $A^mB^m$ as the reference word. The reference operation is $I$ for even $m$ and $BA$ for odd $m$. A bypass arm can perform this known operation. Changing the order contributes a relative sign $(-1)^I$, where $I$ counts B’s preceding A’s. Write $N=\binom{2m}{m}$.

**Proposition 004.2.** The sizes of the two sign classes are $(N+D_m)/2$ and $(N-D_m)/2$, where

$$
D_m=\begin{cases}
0,&m\ \text{odd},\\
\binom m{m/2},&m\ \text{even}.
\end{cases}
$$

**Proof.** Group successive slots into pairs. Swap the first unequal pair. This pairs opposite signs and reverses itself. Any unpaired word consists entirely of AA and BB blocks. It has even inversion count and exists only for even $m$. Choosing the AA blocks gives the displayed difference. $\square$

![At four steps exchanging all letters preserves the sign. At six steps it reverses the sign, so the sign resolves every exchange pair.](assets/hutchison-orders.png)

**Theorem 004.3.** For even $m\ge 2$ the sign is already determined by the fixed-spin clock. For odd $m$ the two readings together recover every word, yet the only answer each can give independently is constant.

**Proof.** Exchanging letters replaces $I$ by $m^2-I$. At even $m$ each clock pair lies inside one sign class. At odd $m$ it has a member in each class. The sign then selects the member. Allow a replacement preserving either report and one can reach every word, first by changing sign within a clock pair if necessary, then by moving within a sign class. This is [Theorem 217.1](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-217-what-must-different-intelligences-agree-upon.md). $\square$

At six steps the clock gives ten reports and the sign gives two. They share one answer and together distinguish twenty. This is the upper bound $20=10\times2$ in (217.3). In this example the two independent reports have the least possible content in common and the greatest possible resolving power together.

<!-- page -->

## 6. Can a blank supply the missing reference?

Move the spin along a row of $K+1$ qubits. The first contains the same unpolarized input. Prepare every other qubit in $|0\rangle$. At step $k$ exchange the states of qubits $k-1$ and $k$, then apply $G_k$ at $k$. Both actions belong to one controlled link $V_k$.

![The fixed arrangement acts repeatedly on one spin. The moving arrangement exchanges the spin with each next blank before applying that step.](assets/hutchison-layouts.png)

Hutchison uses transfers into clean columns in [the proof of §III.B](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L360-L367). I specify the links directly to isolate the role of the blank. The fixed-spin comparison uses a shared data qubit. I make no claim that both layouts are the output of his spatial compiler.

Let $T_j$ insert a spin at position $j$ with blanks elsewhere. For $j\ne\ell$ the overlap of two insertions is $T_j^\dagger T_\ell=|0\rangle\langle0|$. Indeed, the spin in each position is compared with the blank in the other history. Write $P_j=G_j\cdots G_1$. The data after $j$ steps are obtained by the isometry $T_jP_j$.

**Theorem 004.4.** With these preparations the moving clock distinguishes all words containing a change of letter. Only the two constant words remain paired.

**Proof.** The clock comparison of §4 now gives

$$
g_j=\tfrac12\langle0|G_{j+2}G_{j+1}|0\rangle
=\begin{cases}
-1/2 & AA,\ BB,\\
+i/2 & AB,\\
-i/2 & BA .
\end{cases}
$$

Here $P_j$ cancels against its adjoint because the input is unpolarized. One change fixes both letters there. The equal or different marks determine the rest in both directions. For constant words every odd interval gives zero and every even interval the same signed half. The diagonals agree too. $\square$

With $K$ unrestricted letters, the counts of distinct clock reports in the two arrangements are $2^{K-1}$ and $2^K-1$. On our six balanced words they are three and six.

The exchange of A and B in §4 also exchanges the zero and one blanks up to phase. Keeping the blanks fixed removes that symmetry. A known value can participate in the comparison even when its final reading never changes.

<!-- page -->

## 7. One trial with five clock positions

Choose AABB or BBAA with equal probability. I receive one copy of the clock at a time of my choosing. I can make any final measurement of that clock. I have no data qubits, program label, earlier readings or access to the gates.

**Theorem 004.5.** The best probability of a correct choice is $1/2$ with the fixed spin and $5/8$ with the moving spin and zero blanks.

**Proof.** The first result follows from Theorem 004.1. For the moving spin every odd interval has zero overlap. The four-step products are equal. The outside two-step products are both $-I$. Only the middle pair distinguishes the orders. For AABB and BBAA respectively,

$$
R_{31}=\mp\tfrac i2\sqrt{p_1p_3}.
$$

The difference of the two clock states has eigenvalues $\pm\sqrt{p_1p_3}$ and three zeros. For a two-way decision with effect $0\le E\le I$, the advantage over a fair guess is $\operatorname{tr}[E(R_{AABB}-R_{BBAA})]/2$. The positive eigenspace maximizes it. Thus

$$
P_{\rm best}(t)=\tfrac12+\tfrac12\sqrt{p_1p_3}
=\tfrac12+2x^2(1-x)^2\le\tfrac58 .
$$

Equality holds halfway through the transfer. $\square$

![At half transfer the two coherent outcomes have probabilities 3/8 and 1/8 in opposite order. The remaining outcome is one half for either word.](assets/hutchison-odds.png)

At halfway $p_1=p_3=1/4$. The first two outputs project onto $(|1\rangle-i|3\rangle)/\sqrt2$ and $(|1\rangle+i|3\rangle)/\sqrt2$. Choose AABB on the first, BBAA on the second. Guess on every other event. Keeping those events in the denominator matters. The success rate among the two selected outputs alone is $3/4$.

The first output has probability $(p_1+p_3)/2-\operatorname{Im}R_{31}$, which gives the two rates in the figure. At arrival even this advantage disappears. The two programs have the same final data operation, the same pattern of vacated sites and the same final clock.

<!-- page -->

## 8. How far can the comparison reach?

The two programs in §7 offer a sensitive check of the reference itself. Prepare every blank as $|1\rangle$ instead of $|0\rangle$. Now $C$ has eigenvalue $+i$ on the blank. The two favored detector outcomes exchange places. The site counts stay fixed.

### Distinguishing a weak signal from a lost distinction

Suppose a complete run uses all zero blanks with probability $p$ and all one blanks otherwise. Keep no record of the draw. The contrast between the two orders is multiplied by $2p-1$. In this experiment the optimum at halfway becomes

$$
P_{\rm best}=\tfrac12+\tfrac18|2p-1|.
$$

At $p=1/2$ the distinction disappears from the clock. If I keep the one-bit record of the draw, I can reverse the decision rule on the appropriate trials and recover $5/8$. The distribution of physical preparations is the same in both comparisons.

This is an instance of [Addendum 185, §8](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-185-recursive-replacement-finite-resolving-power-and-the-two-readability-horizons.md). The additional bit has meaning because it identifies which relationship to use. Independent randomization of each separate blank is a different preparation.

### Does the signal have to become exponentially small?

For a long clock the contrast coefficient $2|a_0a_K|$ between its two ends never exceeds $2^{1-K}$. Reading successive pairs of letters avoids that particular cost.

**Proposition 004.6.** To examine sites $j$ and $j+2$, choose a fresh run with $x=(j+1)/K$. Then

$$
2|a_ja_{j+2}|\ge\frac{1}{K+1}.
$$

**Proof.** Set $r=j+1$. For the binomial law with $x=r/K$, $p_r$ is a maximum and is at least $1/(K+1)$. The neighboring ratios $p_{r-1}/p_r=(K-r)/(K-r+1)$ and $p_{r+1}/p_r=r/(r+1)$ are each at least one half. Take the geometric mean. $\square$

The coefficient multiplies the appropriate real or imaginary part of $g_j$ in a difference of detector probabilities. The bound assumes control of time and phase and new preparations for different settings. It gives no guarantee about the cost of constructing those controls.

<!-- page -->

## 9. What would it cost to keep just the answer?

In [§V.A](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L581-L605) Hutchison makes a distinction that matters here. A reversible calculation can leave many histories compatible with a reading. Physically resetting a register that contains those histories is a further operation.

Give each word its own orthogonal register state. This is a new register. Its initial state is a uniformly selected word, and the desired output is one prescribed basis state $|y\rangle$ for each report $y=f(w)$. The operation is a joint unitary with a finite bath, independent of the input. There is no other memory. Write $m_y=|f^{-1}(y)|$.

If the bath has dimension $d$ and initial rank $r$, Hutchison’s exact criterion is

$$
m_y r\le d\qquad\text{for every }y .
$$

The $m_y r$ orthogonal input directions have to fit into the $d$ directions above their common output. If they fit for each label, the embeddings can be combined and extended to a unitary. A full-rank finite bath leaves no room for even one exact merger. Merely reading the clock position still merges every order. I need to specify which physical task I mean before applying an erasure bound.

### What survives at finite error?

Order the bath eigenvalues $\lambda_1\ge\cdots\ge\lambda_d$. Allow arbitrary driven unitaries. Count success by measuring the register in the prescribed basis. For one class of size $s$ write $d=qs+h$, $0\le h<s$.

**Proposition 004.7.** One unitary can simultaneously attain the following optimum on every class, with the same success probability for each input in that class.

$$
P_s=\sum_{j=1}^{q}\lambda_j+\frac{h}{s}\lambda_{q+1}.
$$

Omit the last term for $h=0$. The overall mean is $\sum_y m_y P_{m_y}/|X|$.

**Proof.** Conditional on the class, the eigenvalues are $s$ copies of each $\lambda_j/s$. A success projector of rank $d$ collects at most the largest $d$ weights. This is the single-target optimization of [Mohammady, Mohseni and Omar, §2.2](https://arxiv.org/abs/1510.02062). Assign those directions to the $d$ target slots for each label. The assignments have disjoint domains and ranges across labels. Complete the permutation arbitrarily. First applying a Fourier transform across the $s$ words of each class gives each input equal weight on those words at each bath level. The permutation and the final basis test therefore give every input the class mean. $\square$

<!-- page -->

## 10. A finite energy budget

Take a register with $N$ equally likely labels of equal energy. Let its bath have two levels with gap $\Delta>0$, with respective populations $p$ and $1-p$, $1/2\le p\le1$. Count the $k$ required reports. Let $b$ count how many of those reports have at least two input labels.

**Theorem 004.8.** Under the operations of §9, allow mean bath energy gain at most $B\ge0$. The greatest average probability of giving the required report is

```math
P_{\max}(B)=\frac{k}{N}
+\min\left\{\frac B\Delta,\ \frac{b(2p-1)}{N}\right\}.
```

**Proof.** Each final joint basis population is a weighted average of initial populations. A ground slot initially has the maximum $p/N$ and can only lose. An excited slot starts at the minimum $(1-p)/N$ and can only gain. The total gain of excited slots is the mean bath energy increase divided by $\Delta$.

Success events lie in the $k$ report rows, whose total initial population is $k/N$. Their increase is bounded by that total excitation gain. Also a singleton contributes at most $1/N$ and any larger class at most $2p/N$ by §9. This gives both bounds.

Permute the register so one representative of each class occupies its correct row. All other inputs occupy unused rows. For each larger class mix the excited slot of its representative with the ground slot of a second member in an unused row. A rotation through angle $\theta$ gains $(2p-1)\sin^2\theta/N$ in success and costs $\Delta$ times that gain. Disjoint rotations realize every allowed improvement. $\square$

### Return to the six programs

For $p=2/3$ with enough energy, one final spin report gives a success probability of $2/9$. Keeping the referenced sign gives $4/9$. Keeping the fixed-spin clock class gives $2/3$. Retaining all six words gives one. These are success rates for rewriting a supplied word register. The one-trial clock decision in §7 is a different task.

The split matters even at equal $N$ and $k$. With four histories and two reports, class sizes $(3,1)$ give $7/12$ and $(2,2)$ give $2/3$ at the same bath preparation and ample budget. The report count alone misses the difference. This also tests the R²D reading. Giving only the total multiplicity and the number of reports loses a distinction that the list of class sizes preserves.

The bath dimension, spectrum and energy budget are physical inputs. The bound addresses a single driven operation. It includes no restoration of the bath for a second use.

<!-- page -->

## 11. What did the captured orbit retain?

Hutchison makes the same issue tangible in [§VIII.C, Theorem 16(iii)](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L1739-L1745). He distinguishes a reversible three-body evolution from the many incoming histories that can leave the same report of a captured pair. I extend two of his examples of controlled impulses to a family. This tests the same question as the clock experiment. What else must remain unchanged before I can replace one history by another?

Use his units $m_1=m_2=r=1$, $G=1/2$. Begin with tangential velocities $(1,-1)$. At one specified point apply the tangential impulses

$$
J_1=(s-1)/2,\qquad J_2=(s+1)/2,\qquad -1\le s\le1.
$$

The outgoing velocities are $((s+1)/2,(s-1)/2)$. The relative speed falls from two to one in every case. The pair’s relative energy falls from $1/2$ to $-1/4$. Once the interaction is switched off, the relative position, velocity and subsequent orbit agree exactly. The center of mass has acquired momentum $s$ and energy $s^2/4$.

### Which question will the next observer ask?

The surroundings take momentum $-s$ and net energy $(3-s^2)/4$ in an isolated exchange. Two initially stationary unit masses at the impulse sites can each take the opposite local impulse. Their translational energy totals $(1+s^2)/4$, leaving $(1-s^2)/2$ for internal energy. This is an ideal local exchange with the receivers decoupled afterward.

Restrict the preparation to $s=-1,0,1$. The relative orbit gives one class of size three. Exported energy gives classes of sizes two and one. Signed recoil gives three singletons. Applied to a separate register of these three equally likely histories, §10 gives $4/9$, $7/9$ and $1$ at $p=2/3$ with ample budget. The register’s bath energy is independent of the orbital energy ledger.

[Addendum 179, §§1–2](https://github.com/r2dscience/r2d-canon-publication/blob/main/addenda/addendum-179-the-three-body-problem.md) asks when the same pair belongs to a different enclosure. A later encounter with a laboratory at rest can distinguish the center-of-mass motions. Following only relative separation after decoupling cannot.

Hutchison explicitly treats a Newtonian escaper separately. Its tidal interaction persists at finite separation. His continuum of precursors in that problem is conditional on a regular asymptotic map of rank six, including phase, from a higher-dimensional incoming family. The three impulses illustrate the controlled case.

<!-- page -->

## 12. What I would ask Hutchison to try

Hutchison put the operations into a change of coordinates and showed why every clock of a given length could share one rotation. That construction made it possible to ask a more precise question than I asked in Addendum 180.

**Can we change which order the clock reveals by changing only what we call a blank?**

I would start with the two programs in §7. Randomize the program on each trial. Keep its label away from the analyst until scoring. Verify the site populations and final data transfer in separate runs. Calibrate the two-site interferometer with known relative phases. Count every trial, including events outside the two selected outputs.

1. With a fixed unpolarized spin the clock should give equal odds for the two programs.
2. With transport through zero blanks, the first coherent output should occur with probabilities $3/8$ and $1/8$. Changing every blank to one should exchange those rates.
3. Randomizing the relative phase between the two clock sites and withholding its value should remove the contrast in this test.

If the contrast fails after verifying the preparations, gates, phases and timing, I would revisit the proposed implementation. An unexpected contrast in the fixed case would make me look for a further reference. All three predictions follow in the ordinary associative matrix representation. A positive result would leave Hutchison’s proposed exceptional qutrit test open.

The question I would take back to Hutchison is which distinctions survive the particular transfers and intermediate gates of his full compiler. For any specified implementation I would test equality of the clock matrices in §4, using precisely the preparations it admits. If two implementations agree there, a clock alone cannot separate them.

In R²D, the enclosing conditions determine what counts as one history for the next operation. A blank is a particularly revealing case. **It starts in a known state. It leaves the same state behind at every step. Change that state and the evidence for one history becomes evidence for the other.**

### Work evaluated and limits

Luke Hutchison, [*Octonionic reality*](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.pdf), Paper VI of his [six-paper program](https://github.com/lukehutch/gr-qc/tree/65fd6b888f2ae28594ef828030710a15dd30661e), snapshot of December 26, 2026. I use [§III.B](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L330-L372), [§IV.C](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L517-L575), [§§V.A and V.C](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L581-L769) and [§VIII.C](https://github.com/lukehutch/gr-qc/blob/65fd6b888f2ae28594ef828030710a15dd30661e/06_octonionic_reality/octonionic_reality_full.tex#L1718-L1814). The broader cosmological, particle and hypercomputation claims lie outside this review. The accompanying checks include direct evolution of both Hamiltonians and exact finite counts.

[Series introduction and editorial policy](https://github.com/r2dscience/r2d-independent-research#editorial-independence-and-ai-assistance) · [R²D canon](https://r2dscience.github.io/r2d-canon-publication/)

[Print edition](../print/R2D-Evaluation-004-Hutchison.pdf) · [Reproducible checks and scope](../checks/004-hutchison.md)
