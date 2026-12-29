# The Harmony Selects the Notes

*Markus J. Buehler on protein folding and four-part harmony*

**Josh E. Baker** · R²D Evaluation 007 · Published December 28, 2026

**The notes don’t create the harmony. The harmony selects the notes.**

I ask a fourth singer to come in on a particular note. She asks what the other three are singing. I tell her. She says she can’t sing that note. One of the other singers changes his note. Now she can.

What changed about the note I asked her to sing?

For a simple example, suppose the harmony requires three pitch classes, which I will call $X$, $Y$ and $Z$. All three must sound together. Four people are singing. I ask the fourth to sing $X$.

![When the first three voices sing X, X, Y, only Z can complete the harmony. When the second changes to Z, the fourth is free to sing X, Y or Z.](figures/007-buehler/permission.png)

The same note, under the same harmony, has gone from forbidden to permissible. I can say when that happens before anyone sings.

### 1. A musical experiment in replacement

In [Markus J. Buehler’s study](https://www.alphaxiv.org/abs/2612.protein-sequence-structure-tonal-music), two settings of Bach’s BWV 334 differ at 25 pitches. They preserve the entrances of the voices and the set of pitch classes sounding at each onset. In the [worked example](https://github.com/lamm-mit/Protein-Music-Listening/blob/7332dd317cbb10dab6e51f2bd7e53392d7865681/README.md#L13-L17), the soprano can change her note while the harmony is held fixed.

Buehler can read the harmony from the notes. He can also hold that harmony fixed and ask which notes can replace the ones he read. R²D assigns organizing priority to this second relationship. It determines which changes still count as realizations of the same whole.

Protein folding makes the distinction physical. A structure can persist while its constituents move. Which movements can take place together and still realize that structure?

<!-- page -->

## 2. Every trio fits. The quartet fails.

Give me every group of three parts that can occur in an acceptable quartet. Keep the names of the singers. Can I use those lists to decide whether a proposed quartet realizes the harmony?

Consider $XXYY$. Leave out any one singer. The other three have supplied both $X$ and $Y$. The missing singer could supply $Z$. Every trio appears on the appropriate list. Yet nobody in the proposed quartet is singing $Z$.

![Each row keeps three of the proposed four parts and shows a possible completion in the vacated position. None gives the original XXYY.](figures/007-buehler/trios.png)

**Proposition 007.1.** Of the 81 assignments, 54 pass every three-voice comparison. Exactly 36 realize the harmony.

**Proof.** A trio can be completed precisely when it contains at least two different pitch classes. A quartet therefore passes all four tests if no class occurs more than twice. To use all three classes, double one of them in three possible ways, choose its two singers in six ways and place the remaining two notes in either order. This gives $3\cdot6\cdot2=36$. A quartet that passes and omits one class has two copies of each remaining class. There are $3\cdot6=18$ such quartets. $\square$

Each trio had a completion. The four proposed parts needed to be **one another’s** completions.

### The earlier Buehler connection

[Addendum 186](https://github.com/r2dscience/r2d-canon-publication/blob/43ad9eab991a8394aef3bbb3053b0f00458ab354/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md#L208-L247) examined Lee Marom and Buehler’s FormalGen. Its [replacement criterion](https://github.com/r2dscience/r2d-canon-publication/blob/43ad9eab991a8394aef3bbb3053b0f00458ab354/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md#L77-L103) asks which completions each partial design admits. Here $XXY$ and $XYY$ admit exactly the same fourth part. $XXZ$ also admits one fourth part, but a different one. A count of one cannot tell the singer what to sing.

My example isolates one requirement at one instant. The paper also constrains sustained notes and motion across the passage. The 18 extra quartets are errors of my proposed shortcut. Buehler keeps the joint constraint.

<!-- page -->

## 3. The fold gives a residue its neighbors

In a chain, the residue following the first is the second. In folded crambin, residue 35 is also near residue 1. Buehler gives these two kinds of adjacency different voices. One reads along the chain. The other can answer from across the fold.

It is easy to imagine a chain making contact with itself as the melody proceeds. But the time between the first and thirty-fifth positions in a performance measures their separation in the score. It tells us nothing by itself about how long the protein took to fold. The spatial relationship was available to the encoder before the first note sounded.

### What is the physical whole?

In [Addendum 010](https://github.com/r2dscience/r2d-canon-publication/blob/43ad9eab991a8394aef3bbb3053b0f00458ab354/addenda/addendum-010-folded-statehood-occurs-before-the-folding-trajectory.md#L434-L518), I distinguish a folded state from any particular configuration or route into it. Sequence and surroundings constrain the possibilities. For specified conditions $E$, sequence $s$ and a stated criterion for membership in fold $F$, write

```math
\Omega_{F,s,E}=\{x:\ x\text{ is admissible under }s,E
                     \text{ and realizes }F\}.
```

For a local arrangement $a$, let $C(a)$ contain all arrangements of the rest that complete it.

```math
C(a)=\{b:(a,b)\in\Omega_{F,s,E}\}.
```

Two alternatives are freely interchangeable exactly when $C(a)=C(a')$. A measurement can settle every such compatibility question precisely when alternatives it reads as identical admit the same partners. If even one partner works for only one of them, it exposes the missing distinction.

R²D calls this the priority of the enclosing One. A fold selects the combinations that preserve its identity. A residue’s chemical identity can be read from the sequence. Its role in a particular contact depends on the rest of the structure.

### A limit the comparison places on R²D

A composer can stipulate a harmony. Nature owes us no particular classification of folds. If I define a fold by listing the configurations already observed, I can recover that list by construction. To make a physical claim, I have to specify the distinction independently and say what further observation would separate two proposed members.

The molecular coordinates, the score and my set of compatible alternatives each answer different questions. The coordinates allow distances to be measured. The score can put two remote positions into immediate musical relation. My set records what can change together. Its size alone loses the identity of the compatible partners, just as it did for the singer.

<!-- page -->

## 4. What three counts can identify

Count the onsets of C-sharp, F and A. Keep the three totals and discard their order. The striking result of [Buehler’s comparison](https://www.alphaxiv.org/pdf/2612.protein-sequence-structure-tonal-music) is how precisely we can say what survives that operation.

![Thirty-eight Trp-cage models yield 28 distinct lead melodies and 28 triples. For BWV 334, 2,000 selected settings yield 52 triples. A single triple contains 181 settings.](figures/007-buehler/three-counts.png)

**Trp-cage.** The 38 structural models describe one sequence. The three counts distinguish all 28 written lead melodies. Models 28 and 30, however, give the same melody even though their backbone Cα positions differ by a reported root mean square deviation of 0.697 Å. No statistic of that melody can distinguish the two models. Exact recovery of the encoded residues is entirely consistent with this loss.

**BWV 334.** Among 2,000 selected settings of one pattern, the original count triple $(4,16,17)$ admits 181 settings. The two examples on page 1 have this triple in common. Identifying the setting within that class requires at least eight binary answers in the worst case, since $128<181\le256$.

### A consequence of the published counts

**Proposition 007.2.** At least **47,825 unordered pairs** of distinct BWV 334 settings agree on the three counts.

**Proof.** The original class contributes $\binom{181}{2}=16{,}290$. Distribute the remaining 1,819 settings among the other 51 triples. Moving one member from a larger class to a smaller class reduces the number of pairs whenever their sizes differ by at least two. The smallest possible total is therefore

$$
16{,}290+34\binom{36}{2}+17\binom{35}{2}=47{,}825.\quad\square
$$

The same calculation forces at least ten pairs of Trp-cage models to share a melody. These are lower bounds from the published totals. The full class sizes could force more pairs.

Which item do we mean by *one*? One melody, one structural model and one folded state are three distinct answers.

<!-- page -->

## 5. The same freedom, counted two ways

Buehler’s four-part dictionary makes a different round trip from the structure-based score. It pairs $20^4=160{,}000$ four-letter words with 80 patterns of 2,000 selected settings each. For a uniform choice, the information in bits separates into two terms.

$$
\log_2(160{,}000)=\log_2 80+\log_2 2{,}000.
$$

The pattern leaves 2,000 ways to complete the description. The full written setting identifies the word and the word returns that setting. I wanted to know whether even this exact agreement tells us **which part is free to change**.

### Two reversible dictionaries

Use four numbered dials $x,y,z,w$, each with positions 0 through 19. In each dictionary a pair of remainders identifies the pattern. Number the quadruples in each pattern by the first dial, then the second, and so on. Pattern and rank together recover every dial.

$$
\begin{aligned}
A&=\big((x+y)\bmod20,\ (y+z)\bmod4\big),\\
B&=\big((x+w)\bmod20,\ (y+z)\bmod4\big).
\end{aligned}
$$

**Proposition 007.3.** Both dictionaries reproduce the same 80 pattern sizes. Within every pattern, each value appears exactly 100 times at each dial. Yet given an attainable first three positions and the pattern, the last dial has **20 choices in A and one in B**.

**Proof.** In A choose $y$ freely. It fixes $x$ and leaves five choices for $z$. All twenty values of $w$ work. In B choose $y$ and one of five values for $z$. Any $x$ then fixes $w$. Either way there are 2,000 settings. Fixing any one dial leaves 100 settings by the same count. $\square$

Both dictionaries admit $(0,0,0,0)$ in pattern $(0,0)$. Turn the last dial one step. A preserves the pattern. B changes it.

This example puts the same burden on R²D. My multiplicity of 2,000 is correct in both cases. To tell the two organizations apart, I have to retain the relation that selects each completion. [Addendum 217](https://github.com/r2dscience/r2d-canon-publication/blob/43ad9eab991a8394aef3bbb3053b0f00458ab354/addenda/addendum-217-what-must-different-intelligences-agree-upon.md#L165-L195) posed this problem for two dials. Buehler’s work gives it a direct musical interpretation.

<!-- page -->

## 6. When the harmony itself changes

In the chorale experiment the pattern stays fixed while the parts change. In the recursive experiment, Buehler evaluates the new melody with an accompaniment that can also change. This is where the two readings of *harmony selects the notes* separate.

Across 80 runs starting from ten reference proteins, the median share of motif notes agreeing with the current chord or bass rose from 84% to 95%. Median confidence in the predicted structure, measured by mean pLDDT, fell from 90.5 to 51.1. In 70 runs the first measure rose and the second fell. Both rose in five runs. Both fell in five.

**The tonic stayed fixed in all 80 runs. The scale changed in 67. The median share of sites retaining their original chord was 3%.** Those are three different levels at which we might say the music remained the same.

![At least 40 runs are at or below the median retention. At most 10 of those can lie outside the 70 runs showing the opposing changes, leaving at least 30 in the overlap.](figures/007-buehler/overlap.png)

**Proposition 007.4.** At least 30 runs gained agreement and lost prediction confidence while retaining the original chord at a share of sites no greater than the median. At least 17 of those runs also changed scale.

**Proof.** At least 40 runs are at or below the median. Only ten can lack the two opposing changes. At most thirteen retained their scale. Thus at least $40-10=30$ meet the first three conditions and at least $30-13=17$ meet all four. $\square$

These are bounds on runs. The reported 3% is a median over runs. A changed chord can still include a previously sounding pitch. A drop in prediction confidence is also distinct from a measurement of lost physical stability.

Buehler has shown that agreement can increase while much of the harmony used to judge that agreement changes. How much of the gain would the original harmony recognize?

<!-- page -->

## 7. Let the original harmony judge both melodies

I would return one comparison to Buehler. It uses the existing scores. Align the starting and ending motif positions and use the same eligible notes and weights in every comparison. Let $A_{ij}$ be the fraction of notes in melody $i$ that agree with the chord or bass in accompaniment $j$. Write 0 for the start and 1 for the end.

![A two by two comparison. Two entries use each melody with its own accompaniment. Two crossed entries hold either the original melody or original accompaniment fixed.](figures/007-buehler/cross.png)

The following identity separates two contributions to each run’s change.

$$
A_{11}-A_{00}
=\underbrace{(A_{10}-A_{00})}_{\text{original harmony fixed}}
+\underbrace{(A_{11}-A_{10})}_{\text{final melody fixed}}.
$$

If $A_{10}>A_{00}$, the new notes also fit the original harmony better. If $A_{10}\le A_{00}<A_{11}$, the gain requires the changed accompaniment in this comparison. Neither outcome alone identifies the physical cause of a change in the protein.

Now reverse the comparison. Does changing the melody help equally under both accompaniments? The difference

$$
(A_{11}-A_{01})-(A_{10}-A_{00})
$$

is zero when the gain is independent of which accompaniment we use. Its sign and magnitude tell us how much the judgment of the same change depends on the enclosing harmony. Calculate each contrast within each run before summarizing. Subtracting the two reported medians cannot give these answers.

### What would change my assessment

I would count how many of the 70 runs still gain agreement against the original accompaniment. I would also ask whether any change of melody improves agreement under one accompaniment and worsens it under the other. A reversal would demonstrate the dependence directly. If every gain survives at the same size under the original harmony, changing the accompaniment adds nothing to those gains.

<!-- page -->

## 8. What the harmony and the fold share

Buehler’s result is especially interesting to me because the direction in which I learn a relationship can be the reverse of the direction in which that relationship organizes its realizations.

I can listen to four singers and identify their harmony. Having identified it, I can ask one singer to stop. The harmony now tells me something about a note that **isn’t sounding**. In the opening example I can say exactly when the missing note is compulsory and when the singer has a choice.

A list of occupied positions in a protein raises the same issue. Which alternatives could replace the present configuration while preserving the fold? A single structure supplies one realization. R²D locates the identity of the folded state in the relationship shared by the compatible realizations. That is the physical claim behind [Mathematics Before Occupancy](https://github.com/r2dscience/r2d-canon-publication/blob/43ad9eab991a8394aef3bbb3053b0f00458ab354/addenda/addendum-233-mathematics-before-occupancy.md).

In R²D, the fold comes first in defining what counts as a compatible change. This says nothing about a folded molecule existing before its residues. The agreement with Buehler’s work lies in how a specified whole determines where variation is possible. The 2,000 settings are a selected musical repertoire. Their number does not measure the multiplicity of a protein. The crossed comparison on page 7 would tell us how much of the observed improvement belongs to the same musical relationship.

**The harmony selects the notes. The singers realize one of the possibilities.** The scientific question is which changes a physical whole actually permits.

### Sources and verification

Markus J. Buehler, [*A Formally Verified Encoding of Protein Sequence and Structure Into Tonal Music*](https://www.alphaxiv.org/abs/2612.protein-sequence-structure-tonal-music), December 28, 2026. See the [paper](https://www.alphaxiv.org/pdf/2612.protein-sequence-structure-tonal-music), pp. 3–5 for the structure-based code, pp. 18–19 for Trp-cage and the chorale dictionary, p. 21 for the longer strings and p. 25 for the paired runs. The separate search reporting 256,000 distinct 40-residue strings found no exact matches in the specified Swiss-Prot comparison. That result alone cannot establish folding or function.

The [companion](https://github.com/r2dscience/r2d-independent-research/blob/main/checks/007-buehler.md) provides independent Lean and Python checks for the arguments developed here. The dials, quartet and crossed comparison are my tests. The paper supplies the empirical counts. I have not rerun the molecular calculations or the author’s formalization.

[Series and editorial policy](https://github.com/r2dscience/r2d-independent-research/blob/main/README.md) · [Buehler’s guide](https://github.com/lamm-mit/Protein-Music-Listening/blob/7332dd317cbb10dab6e51f2bd7e53392d7865681/README.md#L7-L21) · [R²D and FormalGen](https://github.com/r2dscience/r2d-canon-publication/blob/43ad9eab991a8394aef3bbb3053b0f00458ab354/addenda/addendum-186-enclosing-compatibility-before-compositional-design.md#L239-L247)

[Lean proofs](https://github.com/r2dscience/r2d-independent-research/blob/main/checks/007-buehler/Harmony.lean) · [Verification report](https://github.com/r2dscience/r2d-independent-research/blob/main/checks/007-buehler/audit.txt) · [Four-voice example](https://github.com/r2dscience/r2d-independent-research/blob/main/checks/007-buehler/Which-Note-Fits.html) · [Print edition](https://github.com/r2dscience/r2d-independent-research/blob/main/print/R2D-Evaluation-007-Buehler.pdf)
